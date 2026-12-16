# Day 25: Reusable API Client with Requests Session

## Learning goal

Use `requests.Session()` to share common headers and reuse HTTP
connections. Manage the client with a pytest fixture and close the
Session after the test session.

## Project structure

``` text
API_Testing_Prashanth/
├── .github/workflows/regression_test_suite.yml
├── data/test_data.json
├── tests/test_users_api.py
├── utils/api_client.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── .gitignore
```

## 1. What is requests.Session()?

A normal call such as `requests.get(url)` uses the top-level Requests
API. A Session keeps shared settings, such as headers, and can reuse
connections to the same host.

Instead of:

``` python
requests.get(url)
requests.post(url, json=data)
```

the client uses:

``` python
self.session.get(url)
self.session.post(url, json=data)
```

## 2. API client implementation

Day 25 adds: - `requests.Session()` in the constructor. - Common
`Content-Type` and `Accept` headers. - A shared 10-second timeout. -
GET, POST, PUT and DELETE methods. - Optional query parameters in GET.

A clean reference layout is:

``` python
import requests


class APIClient:
    BASE_URL = "https://jsonplaceholder.typicode.com"
    TIMEOUT = 10

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

    def get(self, endpoint, params=None):
        url = f"{self.BASE_URL}/{endpoint}"
        return self.session.get(
            url, params=params, timeout=self.TIMEOUT
        )

    def post(self, endpoint, data):
        url = f"{self.BASE_URL}/{endpoint}"
        return self.session.post(
            url, json=data, timeout=self.TIMEOUT
        )

    def put(self, endpoint, data):
        url = f"{self.BASE_URL}/{endpoint}"
        return self.session.put(
            url, json=data, timeout=self.TIMEOUT
        )

    def delete(self, endpoint):
        url = f"{self.BASE_URL}/{endpoint}"
        return self.session.delete(
            url, timeout=self.TIMEOUT
        )
```

This is a clean reference layout. The repository's current
implementation has the same core Session behavior, but POST, PUT and
DELETE need consistent indentation.

## 3. Session-scoped pytest fixture

The root `conftest.py` provides this fixture:

``` python
@pytest.fixture(scope="session")
def api_client():
    from utils.api_client import APIClient

    client = APIClient()
    yield client
    client.session.close()
```

How it works: 1. Pytest creates the client when a test first requests
the fixture. 2. Tests share the same client during the test session. 3.
After the tests finish, pytest resumes execution after `yield`. 4.
`client.session.close()` closes the Session.

`yield` separates setup from cleanup. `scope="session"` means pytest
shares one fixture instance across the test session.

## 4. Using the fixture

A test requests the fixture by adding its name as an argument:

``` python
def test_get_users(api_client):
    response = api_client.get("users")
    assert response.status_code == 200
```

The test does not need to create an `APIClient` object. Pytest supplies
the fixture from `conftest.py`. The old local fixture in
`tests/test_users_api.py` is no longer needed.

## 5. Key concepts

  -----------------------------------------------------------------------
  Concept                             Meaning
  ----------------------------------- -----------------------------------
  `requests.Session()`                A reusable Requests session

  `session.headers.update()`          Sets common headers for Session
                                      requests

  `self.session.get()`                Sends GET through the Session

  `params=params`                     Adds query parameters to a GET
                                      request

  `json=data`                         Sends a Python dictionary as a JSON
                                      request body

  `timeout=10`                        Limits how long the client waits
                                      for a response

  `yield` in a fixture                Separates setup from cleanup

  `scope="session"`                   Shares one fixture instance across
                                      the pytest session

  `session.close()`                   Closes the Session and its pooled
                                      connections
  -----------------------------------------------------------------------

## 6. Test commands

Run the full suite from the repository root:

``` powershell
python -m pytest tests -v -s -p no:cacheprovider
```

Run one test file:

``` powershell
python -m pytest tests/test_users_api.py -v -s
```

## 7. Repository review

Reviewed commit: `478a3b58ae72345a6ddd819bf598541f79769042`
(`updated tests and utils`).

### Implemented

-   `APIClient` creates a `requests.Session()`.
-   Common JSON headers are set on the Session.
-   GET, POST, PUT and DELETE use the Session.
-   Requests use a 10-second timeout.
-   GET supports optional query parameters.
-   Root `conftest.py` provides a session-scoped `api_client` fixture.
-   The fixture closes the Session after the test session.

### Follow-up cleanup

-   Fix inconsistent indentation in POST, PUT and DELETE.
-   Remove unused imports and obsolete commented-out fixture code from
    the test module.
-   Add PUT response assertions for `username`, `email` and `id`.
-   Check the DELETE response body against the API's expected behavior.
-   Remove already tracked `.idea` and `__pycache__` directories from
    Git's index. `.gitignore` does not untrack files already committed.
-   Remove `--disable-warnings` from `pytest.ini` while learning, so
    warnings remain visible.

### CI result

GitHub Actions workflow run #14 completed successfully for the reviewed
commit.

[View the GitHub Actions
run](https://github.com/basha92/API_Testing_Prashanth/actions/runs/49825587026)

The workflow uploads reports from `reports/*.html`. This README does not
claim a separate local test execution.

## 8. JSONPlaceholder limitation

JSONPlaceholder is a demo API. Its POST, PUT and DELETE endpoints return
simulated responses. They do not persist changes to the server's data.

These tests validate the returned HTTP status and response content. They
do not prove that a record was permanently created, updated or deleted
in a database.

## 9. Completion checklist

-   [x] Create a reusable `requests.Session()`.
-   [x] Configure common request headers.
-   [x] Use the Session for GET, POST, PUT and DELETE.
-   [x] Keep a shared request timeout.
-   [x] Move the API client fixture into `conftest.py`.
-   [x] Use `yield` for Session cleanup.
-   [x] Run the GitHub Actions workflow successfully.
-   [ ] Apply the code and test cleanup items above.
-   [ ] Confirm generated files are no longer tracked by Git.

## 10. Next learning topics

1.  PATCH requests and partial updates.
2.  API authentication: API keys and Bearer tokens.
3.  JSON Schema response validation.
4.  Mocking requests and testing network failures.
5.  Environment configuration and secrets.
6.  Logging and CI report improvements.
7.  Database validation and contract testing.
