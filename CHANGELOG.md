# Changelog
All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](http://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](http://semver.org/spec/v2.0.0.html).

<!-- insertion marker -->
## [Unreleased]

## [0.11.0] 2026-12-28
### Added
- Send a Sentry warning ("GIE returned no gas storage data") when the GIE API returns no data. Such a run loads nothing
  but does not fail. The request is not retried.

## [0.10.2] 2026-12-28
### Fixed
- Report the mimosa version as the Sentry release (`ternyxmimosa@0.10.2`). dlt replaced it with its own version.
  The name no longer has a "v" before the version, so Sentry can order releases by version.

## [0.10.1] 2026-12-28
### Fixed
- Stop passing dlt import/export schema paths. They do not exist in Cloud Run, so every cold start raised a
  "schema will be overwritten" warning in Sentry. dlt restores the schema from the destination.
### Added
- GitHub workflow that publishes to PyPI (trusted publishing) when a `v*` tag is pushed.

## [0.10.0] 2026-12-09
### Changed
- Require duckdb >=1.5.6,<2 and dlt ^1.33.0. MotherDuck no longer accepts DuckDB 1.3.x and older, which stopped loads.
  (dlt's motherduck extra does not allow DuckDB 2 yet; MotherDuck supports 1.5.x until May 2027.)
- Python upper bound <3.15, required by dlt.
- Install dbt-duckdb in the dbt venv through dlt instead of calling pip directly (works when dlt uses uv).
## [0.9.0] 2025-06-04
### Changed
- Remove Python upper version limit (was <3.13)

## [0.8.0] 2025-06-01
### Changed
- Update Sentry version (removes warning/error)

Note: dlt config follows older (but still supported) format.

## [0.7.0] 2025-02-28
### Changed
- Update dlt to v1.7.0, with associated duckdb client update

Note: dlt config follows older (but still supported) format.

## [0.6.0] 2024-08-03
### Changed
- Update dlt to v0.5.2, with associated duckdb client update

## [0.5.1] 2024-08-02
### Changed
- Pin duckdb==0.9.2 to avoid breaking changes

## [0.5.0] 2024-08-02
### Changed
- POSSIBLE BREAKING CHANGE: Update dbt to accommodate DuckDB v1.0. Rewquires newer versions of DuckDB,
- Create new pipeline version/name

## [0.4.6] 2024-03-03
### Added
- Release version for sentry.io

## [0.4.5] 2024-03-02
### Changed
- Improve query parameters to identify dates for which data exists
- Make some date logic more efficient

### Added
- inline test for date functionality

## [0.4.4] 2024-03-02
### Added
- Added logging of dlt job to sentry.io. Need to specify env variable

### Changed
- Switched of loading of trace data into database as this starts to slow down the jobs significantly

## [0.4.3] 2024-03-01
### Fixed
- Correct missing dates with flexible start and end dates (add where clause to query)

## [0.4.2] 2024-02-23
### Fixed
- Date conversion to integer and back

## [0.4.1] 2024-02-23
### Added
- Functionality to get a list of date for which no data exists in the target
- Sample/WIP code to load this data

## [0.4.0] 2024-02-17
### Changed
- BREAKING CHANGE: Update various package versions, including dlt.

## [0.3.0] 2024-02-16

### Changed
- Update and fix duckdb to v0.9.2 (poetry add duckdb==0.9.2)
- Setting duckdb version using venv.run_module("pip", "install", "duckdb==0.9.2")

## [0.X] 2023-10-XX

### Note
- Either dlt CLI and/or filesystem, or the new dlt version result in higher memory footprint.

### Added
- Store data in Cloudflare R2 destination as parquet format (note: dbt transformations will result in an error)
- duckdb CLI but only for development (duckdb file in main folder)

## [0.2.1] 2023-10-17

### Added
- dlt CLI is installed - not sure if we want to keep this
- dlt filesystem extra is installed

### Changed
- Version/patch bump for dlt, fixing MotherDuck/DuckDB destination (v0.9.1)
- Version/patch updates for all required packages

## [0.2.0] 2023-10-16

### Changed
- Use duckdb version >=0.9.1

## [0.0.12] 2023-09-26

### Changed
- Undo the fix duckdb to v0.8.1 (did not get desired result)
- Setting duckdb version using venv.run_module("pip", "install", "duckdb==0.8.1")

## [0.0.11] 2023-09-26

### Changed
- Cleanup logging messages.
- Fix DuckDB to v0.8.1 (v0.9 breaks motherduck)

## [0.0.10] 2023-09-25

### Changed
- Code cleanup.

## [0.0.6] 2023-09-24

### Added
- Additional logging, more frequent.

## [0.0.5] 2023-09-24

### Added
- Additional logging in landing and reporting pipeline

## [0.0.4] 2023-09-24

### Added
- Forcing reporting pipeline to run

## [0.0.3] 2023-09-24

### Added
- Logging entry for reporting pipeline

## [0.0.2] 2023-09-23

### Fixed
- dbt transform files are now included with the distribution package

## [0.0.1] 2023-09-23

### Added
- Initial version. Loads data from [GIE REST API](https://agsi.gie.eu/) into [motherduck](https://motherduck.com/).
- API key and motherduck token need to be set in environment variables, `ENV_GIE_XKEY` and `DESTINATION__MOTHERDUCK__CREDENTIALS` respectively.
- Published on pypi as [ternyxmimosa](https://pypi.org/project/ternyxmimosa/): `pip install ternyxmimosa`
- Within a Python code, use (for example): `import mimosa.cli as mimosa`

## [working_notes]

### Added
- Setup core dependencies:
    - poetry add dlt
    - poetry add dlt[duckdb]
    - poetry add python-dotenv
    - poetry add loguru
    - poetry add streamlit
        - Temporary conflict with DuckDB version. Solved for now by fixing pandas to the latest (DuckDB) compatible version:
            - poetry add pandas=2.0.3
            - poetry add streamlit
        - Check back end of sep 2023 as the latest version of DuckDB should address this issue.
    - poetry add dlt[motherduck]
- dlt pipeline to load GIE EU gas data into DuckDB
    - load load_info (lineage related) data into destination database
    - materialize as table in dbt_project.yml
    - Re-create as class structure
- Adding motherduck as a destination.
- dbt structure for data transformations
    - Loading from source.yml loads all data in stage
    - loading from stage_gas_staging loads just the last dtl loaded data (as it is a dbt full load, just the new data is loaded)
    - adding country reporting table - for annual consumption data
    - Consider loading from stage_gas directly: should load everything again.
    - Consider using dbt incremental load
- In pyproject.toml, set tool.poetry.name different from the packag name (add 'ternyx.' prefix)

- LINKING NOTES:
    - stage_gas._load_info__loads_ids.value = storage._dlt_load_id

- PIPELINE DOES NOT LOAD ANY DATA ANYMORE. No code changes at all since last night; at least not that I realize.
    - remove this logic: created_at=dlt.sources.incremental("gasDayStart", initial_value=
    - it solved it; but changing the initial_value date did not seem to have any positive impact.

### Dev Environment setup
- Mostly done using VS Code devcontainer and Poetry
- Separately:
    - pipx install dbt-duckdb --include-deps

### Fixed
- None

### Changed
- None

### Removed
- None

