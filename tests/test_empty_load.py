import datetime

import dlt
import dlt.common.runtime.sentry as dlt_sentry
import pytest
from dlt.common.runtime.telemetry import stop_telemetry

from mimosa.pipelines import GEI

API_URL = "https://agsi.gie.eu/api"
ROW = {"gasDayStart": "2026-12-26", "code": "eu", "full": "60.1"}


@pytest.fixture()
def events(monkeypatch, tmp_path):
    """Runs dlt with Sentry on, and collects the events instead of sending them."""
    events = []

    def capture_envelope(_transport, envelope):
        event = envelope.get_event()
        if event:  # dlt also sends performance traces, which are not events
            events.append(event)

    monkeypatch.setattr(
        dlt_sentry._SentryHttpTransport, "capture_envelope", capture_envelope
    )
    monkeypatch.setenv("RUNTIME__SENTRY_DSN", "http://key@localhost/1")
    monkeypatch.setenv("RUNTIME__DLTHUB_TELEMETRY", "false")
    monkeypatch.setenv("DLT_DATA_DIR", str(tmp_path / "dlt"))
    monkeypatch.chdir(tmp_path)
    stop_telemetry()  # dlt only initializes Sentry once per process, so let each test start it again
    yield events
    stop_telemetry()


@pytest.mark.parametrize(
    "payload", [{"total": 0, "data": []}, {"total": 0, "data": None}, {"total": 0}]
)
def test_empty_load_sends_one_warning_and_does_not_retry(
    events, requests_mock, payload
):
    api = requests_mock.get(API_URL, json=payload)

    GEI(destination="duckdb").run_landing_pipeline(reporting_update=False)

    assert api.call_count == 1
    assert [(e["level"], e["message"]) for e in events] == [
        ("warning", "GIE returned no gas storage data")
    ]
    assert events[0]["tags"]["gas_day"] == "latest"
    assert events[0]["contexts"]["GIE response"] == {"total": 0}


def test_empty_load_reports_the_requested_gas_day(events, requests_mock):
    requests_mock.get(API_URL, json={"data": []})

    GEI(destination="duckdb").run_landing_pipeline(
        gas_date=datetime.date(2026, 11, 30), reporting_update=False
    )

    assert [e["tags"]["gas_day"] for e in events] == ["2026-11-30"]


def test_load_with_data_sends_no_warning(events, requests_mock):
    requests_mock.get(API_URL, json={"data": [ROW]})

    GEI(destination="duckdb").run_landing_pipeline(reporting_update=False)

    assert events == []
    with dlt.attach("gas_storage_v2", destination="duckdb").sql_client() as client:
        assert client.execute_sql("select count(*) from landing.storage") == [(1,)]
