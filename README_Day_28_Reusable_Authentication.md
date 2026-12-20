# Day 28: Reusable API Authentication Framework

## Goal

Build a reusable authentication setup in the API test framework. Authentication settings should be configured once in the API client instead of being repeated in every test.

## What I learned

- Configure a reusable `requests.Session()`.
- Set common request headers at session level.
- Configure Basic Authentication using `session.auth`.
- Read credentials from environment variables.
- Use `monkeypatch.setenv()` in pytest fixtures.
- Test successful and unsuccessful Basic Authentication.
- Pass optional headers to API requests.

## 1. Reusable API client

The `APIClient` accepts a configurable base URL, optional authentication, and optional headers.

```python
import requests


class APIClient:
    TIMEOUT = 10

    def __init__(self, base_url, auth=None, headers=None):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()

        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

        if headers:
            self.session.headers.update(headers)

        if auth:
            self.session.auth = auth
```

A session lets the client reuse common settings across requests. For Basic Authentication, `requests` accepts a username and password tuple:

```python
auth = ("testuser", "testpass")
self.session.auth = auth
```

## 2. Environment variables

Credentials should not be hard-coded in test code. Read them from environment variables:

```python
import os

username = os.getenv("API_USERNAME")
password = os.getenv("API_PASSWORD")
```

For a temporary PowerShell session, set test credentials with:

```powershell
$env:API_USERNAME = "testuser"
$env:API_PASSWORD = "testpass"
```

These values are available to processes started from that PowerShell window. Use test-only credentials for practice.

## 3. Pytest fixture for Basic Authentication

The `basic_auth_client` fixture uses `monkeypatch.setenv()` to provide test credentials and creates an API client for HTTPBin.

```python
import os
import pytest
from utils.api_client import APIClient


@pytest.fixture
def basic_auth_client(monkeypatch):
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
```

The fixture closes the session after the test finishes.

## 4. Basic Authentication tests

HTTPBin provides an endpoint for testing Basic Authentication.

### Valid credentials

The successful authentication test sends a request to:

```text
/basic-auth/testuser/testpass
```

Expected checks:

- Status code is `200`.
- The response field `authenticated` is `True`.
- The response field `user` is `testuser`.

### Invalid credentials

The negative test uses an incorrect password and expects status code `401 Unauthorized`.

These tests check whether the service accepts or rejects the supplied credentials.

## 5. Optional request headers

The API client supports optional headers, so a test can send a custom header without changing the shared client configuration.

```python
response = api_client.get(
    "/users/1",
    headers={"X-API-Key": "test-key"}
)
```

**Important limitation:** The custom API key header test in this project sends a dummy header to JSONPlaceholder. JSONPlaceholder does not validate that key. The test demonstrates how to send a custom header, not how to prove that API-key authentication works.

The same distinction applies to sending a Bearer token to a service that does not validate it. To test authentication, use an endpoint that checks the credentials or token.

## 6. Updated API client fixture

The regular `api_client` fixture uses JSONPlaceholder as its base URL:

```python
base_url = "https://jsonplaceholder.typicode.com"
```

It creates the client for normal API tests and closes the session after use.

## 7. Running the tests

Run the Basic Authentication tests:

```powershell
pytest tests/test_authentication.py -v
```

Run the full test suite:

```powershell
pytest -v
```

If your project uses a virtual environment, activate it before running these commands.

## 8. Repository review

The Day 28 implementation was reviewed in the GitHub repository.

- Commit: `0d47655519a03c923f8f5e18e75b470485db9bd4`
- Commit message: `added reusable authentication`
- GitHub Actions Regression Suite: completed successfully.

[View the GitHub Actions run](https://github.com/basha92/API_Testing_Prashanth/actions/runs/50362782072)

### Review notes and suggested improvements

1. **PATCH URL consistency:** Make sure `patch()` removes a leading slash from the endpoint when building the URL, as the other request methods do:

   ```python
   url = f"{self.base_url}/{endpoint.lstrip('/')}"
   ```

2. **Custom-header test name:** Name the JSONPlaceholder test to show that it checks custom-header sending. Avoid naming it as though JSONPlaceholder validates an API key.

3. **Session cleanup:** Keep fixture cleanup consistent by closing each client session after the test.

4. **Unused imports:** Remove imports that are not used.

A successful CI run confirms that the configured test suite passed in that run. It does not, by itself, prove that every authentication type is being validated by the remote service.

## 9. Key takeaways

- Configure shared authentication in the API client.
- Use `requests.Session()` to reuse headers and authentication settings.
- Use `session.auth` for Basic Authentication.
- Keep credentials out of source code and read them from environment variables.
- Use pytest fixtures to provide and clean up authenticated clients.
- Sending an API key or Bearer token is not proof of authentication unless the server validates it.

## Next lesson: Day 29

**API response schema validation**

Learn to validate the structure and data types of JSON responses, not just the HTTP status code.
