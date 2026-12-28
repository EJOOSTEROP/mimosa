import dlt.common.runtime.sentry as dlt_sentry
import sentry_sdk
from dlt.common.configuration.specs import RuntimeConfiguration

from mimosa.pipelines import SENTRY_RELEASE


def test_release_is_kept_after_dlt_initializes_sentry(monkeypatch):
    events = []
    # Returning None (from append) drops the event, so nothing is sent.
    monkeypatch.setattr(
        dlt_sentry, "before_send", lambda event, _hint=None: events.append(event)
    )
    config = RuntimeConfiguration(
        pipeline_name="test", sentry_dsn="http://key@localhost/1"
    )

    try:
        dlt_sentry.init_sentry(config)
        sentry_sdk.capture_message("test")
    finally:
        dlt_sentry.disable_sentry()

    assert [event["release"] for event in events] == [SENTRY_RELEASE]
