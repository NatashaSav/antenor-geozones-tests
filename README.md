# Antenor Geozones UI Automation

This project provides automated UI tests for the Antenor Geozones module. It verifies authentication, Circle and Polygon geozone creation, Polygon GeoJSON import, geozone deactivation, API responses, and persisted geozone data.

## Technologies

- Python 3.12
- pytest
- Playwright for Python
- pytest-playwright
- pytest-html
- python-dotenv
- jsonschema

The tests use pytest fixtures and Playwright's Chromium browser with the Page Object Model.

## Project Structure

```text
pages/
  login_page.py
  monitoring_page.py
  geozones_page.py

tests/
  ui/
    conftest.py
    test_authentication.py
    test_geozones.py
  schemas/
    circle_geozone.schema.json
    polygon_geozone.schema.json

test-data/
  polygon.geojson

utils/
  geozone_data.py
  geozone_helpers.py
  geozone_assertions.py

.env.example
pytest.ini
requirements.txt
requirements-dev.txt
TEST_SCENARIOS.md
```

- `pages/` contains the Login, Monitoring, and Geozones Page Object classes.
- `tests/ui/conftest.py` loads environment variables and provides session credentials and geozone cleanup fixtures.
- `tests/ui/test_authentication.py` contains the authentication test.
- `tests/ui/test_geozones.py` contains geozone creation, import, and deactivation tests.
- `tests/schemas/` contains Draft 2020-12 JSON Schemas used to validate Circle and Polygon API response data.
- `test-data/polygon.geojson` provides the Polygon GeoJSON uploaded by the Polygon import test.
- `utils/` contains test-data generation, geozone workflow helpers, API response retrieval, JSON Schema validation, and data assertions.
- `pytest.ini` configures test discovery, Python import paths, Chromium execution, screenshots, traces, and HTML report output.
- `requirements.txt` contains the pinned project dependencies.
- `requirements-dev.txt` contains the project dependencies with minimum version constraints.
- `TEST_SCENARIOS.md` describes the implemented coverage and proposed scenarios.

## Prerequisites

- Python 3.12. The project environment used Python 3.12.2.
- pip
- Playwright Chromium browser binaries

The repository does not declare a `pyproject.toml` or `requires-python` constraint.

## Installation

The repository is a subproject of `qa-automation-framework`.

### macOS/Linux

```bash
git clone https://github.com/NatashaSav/antenor-geozones-tests.git
cd antenor-geozones-tests

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

python -m playwright install chromium
```

### Windows PowerShell

```powershell
git clone https://github.com/NatashaSav/antenor-geozones-tests.git
cd antenor-geozones-tests

py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

python -m playwright install chromium
```

On Windows Command Prompt, activate the virtual environment with:

```bat
.venv\Scripts\activate.bat
```

The pinned `requirements.txt` is recommended for reproducible test execution.
Alternatively, `requirements-dev.txt` can be used to install dependencies using minimum version constraints:

```bash
python -m pip install -r requirements-dev.txt
```

## Environment Configuration

The test fixture loads `.env` relative to the project root and requires:

- `UI_BASE_URL`: base URL of the Antenor application.
- `ANTENOR_USERNAME`: account username used for UI login.
- `ANTENOR_PASSWORD`: account password used for UI login.

Create `.env` from the example:

macOS/Linux:

```bash
cp .env.example .env
```

Windows:

```powershell
Copy-Item .env.example .env
```

Example `.env` values:

```dotenv
UI_BASE_URL=https://example.com
ANTENOR_USERNAME=<username>
ANTENOR_PASSWORD=<password>
```

Do not commit `.env` or real credentials.

## Running Tests

Run the complete test suite:

```bash
pytest
```

Run a specific test file:

```bash
pytest tests/ui/test_authentication.py
pytest tests/ui/test_geozones.py
```

Run a specific test:

```bash
pytest tests/ui/test_authentication.py::test_user_can_sign_in
pytest tests/ui/test_geozones.py::test_user_can_create_circle_geozone
pytest tests/ui/test_geozones.py::test_user_can_import_polygon_geozone
pytest tests/ui/test_geozones.py::test_user_can_deactivate_geozone
```

Chromium is selected through `pytest.ini`.

## Test Coverage

Implemented automated tests include:

- Authentication: successful login and verification that the Monitoring page opens.
- Circle geozone creation: draw a Circle, submit the form, validate the API response and persisted data, validate it against the Circle JSON Schema, and verify the geozone card.
- Polygon GeoJSON import: upload `test-data/polygon.geojson`, validate the API response and persisted data, validate it against the Polygon JSON Schema, and verify the geozone card.
- Circle and Polygon deactivation: create a geozone, deactivate it through the UI, verify that it leaves the active card list, and verify inactive status through the API.

The test suite does not implement all scenarios listed in [TEST_SCENARIOS.md](TEST_SCENARIOS.md). That file distinguishes implemented coverage from proposed scenarios.

## Reports and Artifacts

- The HTML report is generated at `artifacts/report.html`.
- Failure screenshots and Playwright traces are stored under `artifacts/test-results/`.
- `pytest.ini` enables screenshots and tracing only on failure.

Open the report with a browser:

- macOS: `open artifacts/report.html`
- Linux: `xdg-open artifacts/report.html`
- Windows: `start artifacts/report.html`

The Playwright trace for a failed test can be opened with:

```bash
python -m playwright show-trace artifacts/test-results/<test-output-directory>/trace.zip
```

## Implementation Details

- Page Objects centralize locators and UI interactions for Login, Monitoring, and Geozones pages.
- Session fixtures load credentials and the base URL; the geozone fixture removes geozones created during a test.
- Circle and Polygon geozone names and descriptions are generated uniquely for test independence.
- Circle and Polygon creation capture the application POST response.
- Created geozones are retrieved through the application's geozone list API and validated by status, ID, type, fields, activity, and JSON Schema.
