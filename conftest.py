import os
import json
import pytest

from datetime import datetime
from pathlib import Path
from utils.api_client import APIClient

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
    #from utils.api_client import APIClient

    client = APIClient(base_url="https://jsonplaceholder.typicode.com")

    yield client

    client.session.close()

#day-28 - fixture for api keys
#Understand the fixture:
#1. monkeypatch.setenv() temporarily sets environment variables for the test.
#2. os.getenv() reads those variables.
#3. APIClient() receives the credentials.
#4. The session applies Basic Authentication to its requests.
#5. yield provides the client to the test.
#6. client.session.close() closes the session after the test.
@pytest.fixture
def basic_auth_client(monkeypatch):

    # Dummy credentials for testing
    monkeypatch.setenv("API_USERNAME", "testuser")
    monkeypatch.setenv("API_PASSWORD", "testpass")

    username = os.getenv("API_USERNAME")
    password = os.getenv("API_PASSWORD")

    client = APIClient(
        base_url="https://httpbin.org",
        auth=(username, password)
    )

    yield client

    client.session.close()

#for patient details practice:
@pytest.fixture
def patient_api_client():
    client = APIClient(
        base_url="https://api.qaautomationlabs.com"
    )

    yield client

    client.session.close()