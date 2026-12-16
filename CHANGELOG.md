# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.21.1] - 2026-12-15

### Fixed
- Install the Playwright driver's `libatomic1` dependency in the Python CI job.

## [0.21.0] - 2026-12-15

### Removed
- Deleted no longer needed `primary key.md` notes

### Fixed
- Fixed grid view rendering staggered rows when filtering is active. The grid now uses a single flat row container instead of pre-split page divs, so filtering never leaves partially-filled rows. Print paging is preserved by dynamically regrouping visible cards into `print-page` chunks (16 per page) at print time, then restoring the flat layout afterwards.

## [0.20.0] - 2026-08-11

### Added
- Added stable `id` field as the primary key for every record, replacing MAC address as the record identity.
- Added `src/record_id.py` with base62 ID generation (5-character default, configurable via `QRCHIVE_RECORD_ID_LENGTH` env var), safety validation, and normalization logic.
- Existing CSV files without an `id` column are automatically migrated on first read; generated IDs are persisted immediately.
- Safe manually-entered IDs (URL-unreserved characters only: `A-Z a-z 0-9 _ . ~ -`) are preserved; unsafe or duplicate IDs are regenerated.
- Added `tests/test_record_id.py` covering ID generation, safety validation, normalization, and API integration (update/delete by ID, MAC change, CSV persistence).
- Added `test_id_column_toggle_is_unchecked_by_default` and `test_product_column_toggle_is_checked_by_default` tests to `test_qr_visibility.py`.

### Changed
- Updated README and DEVELOPMENT guide
- Added `[Changelog](CHANGELOG.md)` link to the README navigation bar.
- Edit and delete API routes changed from `/matter/<mac>` to `/matter/<record_id>`.
- Frontend JS updated to use `recordId` / `originalRecordId` instead of MAC for all CRUD operations and URL state.
- Table rows and grid cards now carry `data-record-id` attribute (in addition to `data-mac` for reference).
- `id` column is hidden by default in the column toggle (alongside `QR`).
- Import no longer de-duplicates by MAC; all imported rows are appended with unique IDs assigned.
- Increased QR code size in print rendering mode by 50px (from 110px to 150px) to reduce waste whitespace.

## [0.13.0] - 2026-08-04

### Added
- Added `@spaceavocado/librarian` as a new JavaScript dependency for query parsing; adapted via a custom `normalizeQuery` pre-processor (translating bare tokens and `field=value` syntax into librarian's quoted-term format) and a `buildSearchContext` helper that flattens record fields into a searchable string with field-prefixed tokens.
- Added `src/static/js/filter_query.js` implementing client-side product filtering with support for wildcard patterns (prefix, suffix, contains) and exact quoted-string matching.
- Added JavaScript unit tests for filter query logic (`tests/js/test_filter_query_logic.js`).
- Added Playwright integration tests for filter query UI behaviour (`tests/test_filter_query_playwright.py`).

### Changed
- Reorganised JavaScript test files into a dedicated `tests/js/` subdirectory (moved `test_version_logic.js` and `test_whats_new_logic.js`).
- Updated all GitHub Actions to their latest versions and switched the Node.js container to `node:24-slim` to resolve Node.js 20 deprecation warnings.

### Fixed
- Fixed pytest collecting zero tests in GitHub Actions by explicitly setting `PYTHONPATH` to `src/` in the CI run step, ensuring test imports (e.g. `from app import app`) succeed during collection.
- Fixed JavaScript tests collecting zero tests in GitHub Actions by updating the test glob from `tests/*.js` to `tests/js/*.js` to match the reorganised test file location.

## [0.12.0] - 2026-04-19

### Added
- Display pairing code in device cards.

### Fixed
- Print view rendering, 4x4 per page.
- Enhanced JUnit summary parsing to correctly count skipped, disabled, and ignored test cases.

## [0.11.0] - 2026-03-10

### Added
- Integrated Python and Node.js unit testing into the CI/CD pipeline using GitHub Actions.
- Included unit test summaries and JUnit XML artifacts in GitHub Actions workflow.
- Modernized JavaScript tests using the built-in `node:test` runner and `node:assert` module.
- Added a startup message to `src/app.py` that prints the data file path for debugging.
- Added Grid View and Print View screenshots to `README.md`.
- Enhanced license data extraction from `node_modules` in `src/licenses.py` to include license types and repository URLs.
- Added a "No Intermediate States" guideline to `Agents.md` for `CHANGELOG.md` updates.
- Added comprehensive regression tests for the common JUnit XML test reporter script.

### Changed
- Refactored CI/CD workflow to use separate, parallel jobs for Python (`ghcr.io/astral-sh/uv` container) and Node.js (`node:20-slim` container).
- Configured JavaScript tests to run using `npm test` within the `node:20-slim` container for better environment isolation.
- Converted large images in `README.md` to thumbnails for a more compact and organized layout using `<img>` tags.
- Improved test isolation in `tests/conftest.py` by using a temporary CSV file for `MATTER_DATA_PATH`.
- Updated `pyproject.toml` with `pytest` configuration for better test discovery.
- Enhanced CI/CD pipeline to fail the build if either Python or JS tests have zero passes or any failures/errors.

### Fixed
- Improved test summary extraction in GitHub Actions by implementing a robust, common shell script (`scripts/parse_junit.sh`) that correctly handles multiple JUnit XML formats, even when tags appear in error messages.
- Fixed Node.js test runner in GitHub Actions by adding missing `--test` flag and ensuring correct reporter configuration.
- Streamlined GitHub Actions workflow by removing redundant output redirection and error suppression in JavaScript tests.
- Restored `npm test` functionality to work locally without arguments by including the `tests/*.js` pattern in `package.json`.
- Updated GitHub Actions workflow to use `node --test` directly for better control over arguments and reporting.
- Fixed Node.js unit tests in GitHub Actions by correctly passing test files to the `node --test` command.
- Updated `package.json` test script to allow flexible argument passing.

## [0.10.0] - 2026-03-08

### Fixed
- Remove tracked `__pycache__` files from the repository and added them to `.gitignore`.

## [0.9.1] - 2026-03-08

### Added
- Increment version to 0.9.1.

## [0.9.0] - 2026-03-08

### Added
- Added printable grid view for devices, allowing users to print device QR codes in a tidy 4x4 grid layout. (Fixes [#5](https://github.com/dsheehan/qrchive/issues/5))
- Optimized print view space efficiency by reducing whitespace and adjusting card sizes.

## [0.8.0] - 2026-03-08

### Added
- Added Grid View for devices, allowing users to toggle between a list view and a QR-centric grid view. (Fixes [#4](https://github.com/dsheehan/qrchive/issues/4))
- Persistent view preference using `localStorage`.
- Dynamic QR code rendering in the grid using `QRCodeStyling` with Canvas for identical visual consistency with the QR modal.
- Enhanced search filtering to support both list and grid views simultaneously.

## [0.7.1] - 2026-03-08

### Added
- Made the version number in the navbar a link to the corresponding GitHub release.
- Added a new `src/static/js/utils.js` for shared utility functions, reducing code duplication in tests.
- New unit tests for repository slug extraction (`tests/test_github_repo_logic.py`).
- New Node.js tests for "What's New" modal data handling (`tests/test_whats_new_logic.js`).

### Changed
- Switched "What's New" modal to fetch and render pre-rendered HTML release notes from the GitHub API using the `Accept: application/vnd.github.v3.html+json` header. (Fixes [#3](https://github.com/dsheehan/qrchive/issues/3))
- Refactored `isNewerVersion` function from `matter.js` into `utils.js` for better testability.
- Improved repository URL parsing in `app.py` to handle more formats and edge cases.
- Updated `style.css` to properly style the HTML elements in the release notes.

## [0.7.0] - 2026-03-06

### Fixed
- Fixed a bug where `window.APP_CONFIG` was not correctly initialized because it was looking for data attributes on the `<html>` element instead of the `<body>` element.
- Improved `isNewerVersion` JavaScript function to correctly handle non-numeric version segments and prevent false positives on invalid version strings.

### Added
- Comprehensive test suite for the version check mechanism, including JavaScript logic tests and Python integration tests.
- Console logging for `fetchLatestRelease` results to aid in debugging version checks.

## [0.6.2] - 2026-03-06

### Added
- Added screenshots to the README.md to showcase the application interface.
- On startup, if `/data/matter.csv` doesn't exist locally, it is now automatically created from a template.

## [0.6.1] - 2026-03-05

### Added
- Expanded "Project Structure" in `DEVELOPMENT.md` to include key files (e.g., `scripts/`, `Agents.md`, `services.py`, `licenses.py`, `.github/workflows/`).
- Added "Maintenance & Releases" section to `DEVELOPMENT.md` explaining the use of AI agent prompts.
- Added header and purpose description to `Agents.md`.

## [0.6.0] - 2026-03-04

### Changed
- Merged `release.yml` into single `docker-image.yml` workflow with conditional release steps.

## [0.5.4] - 2026-03-04

### Changed
- The `viewOnGithub` link in the "What's New" modal now uses the repository URL from `pyproject.toml`.
- Updated `README.md` to be more user-focused, highlighting Docker deployment and `docker-compose`.
- Moved developer-focused information (build from source, project structure) to `DEVELOPMENT.md`.

## [0.5.3] - 2026-03-04

### Changed
- Updated `Agents.md` to make CHANGELOG updates mandatory during version bump.
- Updated `Agents.md` to specify that `[Unreleased]` section should be converted to the new version number.
- Updated `Agents.md` to use `origin` instead of `upstream` as the default remote name for git tags.

## [0.5.2] - 2026-03-04

### Added
- Added Docker pull command to the release notes generated during the release process.
- Added "Update CHANGELOG.md Prompt" to `Agents.md` with instructional workflows for maintaining the `[Unreleased]` section.

### Changed
- Updated `scripts/extract_release_notes.py`: Added support for an optional `image_name` argument to append a `docker pull` command in a `### Docker Image` section.
- Updated `.github/workflows/release.yml`: Modified the `changelog_reader` step to pass the Docker registry and image name to the extraction script.

## [0.5.1] - 2026-03-04

### Added
- Created `scripts/extract_release_notes.py`: A cleaner, more maintainable script to parse `CHANGELOG.md` for a specific version.

### Changed
- Moved the release notes extraction logic from an inline Python script in `.github/workflows/release.yml` to a dedicated script in `scripts/extract_release_notes.py`.
- Updated `.github/workflows/release.yml`: Replaced the complex inline Python with a simple call to the new script, passing the version as an argument.

## [0.5.0] - 2026-03-04

### Added
- Increment version to 0.5.0.
- Rename project to QRchive

## [0.3.4] - 2026-03-04

### Fixed
- Fixed NameError in release workflow.
- Incremented version to 0.3.4.

## [0.3.3] - 2026-03-04

### Changed
- Incremented version to 0.3.3.

## [0.3.2] - 2026-03-04

### Fixed
- Increase project version in all relevant files.
- Updated release.yml to use CHANGELOG.md

## [0.3.1] - 2026-03-04

### Fixed
- Increase project version in all relevant files.
- Updated release preparation instructions.

## [0.3.0] - 2026-03-04

### Added
- Release and CI badges to README.
- Dynamic population of licenses from project metadata.
### Changed
- Refactored CSV handling logic into `services.py`.
- Updated project description.
- Optimized script loading and removed inline scripts.
- Cleaned up unit tests to use pytest style.
- Set navbar to navigate to home.
### Removed
- Unused qrcode page and script references.

## [0.2.0] - 2026-02-21

### Added
- Documentation for version incrementing workflow.

## [0.1.0] - 2026-02-21

### Added
- Initial implementation to show Matter devices in a table.
- Modal popup to display QR Codes.
- Support for adding, editing, and deleting device rows.
- CSV export/import feature for backup and restore.
- Support for scanning QR code data directly from the web browser.
- Open source licenses page.
- Health check endpoint returning the project version.
- Version display in the navbar and update checks against GitHub releases.
- Docker support with GitHub Container Registry (GHCR) integration.
- GitHub Actions workflow for automated releases.
- Responsive styling using the Halfmoon CSS framework.
- Initial project structure and documentation.
