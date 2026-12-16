import json
import pytest
from datetime import datetime
from pathlib import Path

@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    # Create a report directory and use a Windows-safe timestamp in the filename.
    report_dir = Path(config.rootpath) / "reports"
    report_dir.mkdir(parents=True, exist_ok=True)
    now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    config.option.htmlpath = str(report_dir / f"report_{now}.html")

@pytest.fixture(scope="session", autouse=True)
def setup_teardown():
    print("\nSetting up resources...")
    yield
    print("\nTearing down resources...")

@pytest.fixture(scope="module")
def load_test_data():
    json_file_path = Path(__file__).parent / "data" / "test_data.json"
    with open(json_file_path, "r") as file:
        data = json.load(file)
    return data


@pytest.fixture(scope="session")
def api_client():
    from utils.api_client import APIClient

    client = APIClient()

    yield client

    client.session.close()

