# Day 42: Mocking API Errors and Exceptions

## 1. Learning Objectives

Today, I learned how to simulate different API failures using mocking techniques.

The main objectives were:

- Mock connection errors.
- Mock request timeout exceptions.
- Mock invalid JSON responses.
- Use `pytest.raises()` to verify expected exceptions.
- Use `side_effect` to simulate exceptions.
- Understand the difference between request failures and response-parsing failures.

## 2. Concepts Learned

### 2.1 Connection Error

A connection error occurs when the client cannot establish a connection with the API server.

Examples:
- Server is unavailable.
- Network connection is interrupted.
- Connection is refused.

In this test, `requests.exceptions.ConnectionError` is raised manually to simulate a connection failure without making a real API request.

### 2.2 Timeout Exception

A timeout occurs when the API request takes longer than the allowed time.

In this test, `requests.exceptions.Timeout` is raised manually to simulate a timeout.

The test verifies that the API client correctly propagates the timeout exception.

### 2.3 Invalid JSON Response

An API may return a response that is not valid JSON, even though the client expects JSON data.

For example, the server might return an HTML error page instead of a JSON response.

In this test:
- A mock response is created with HTTP status code 500.
- `side_effect` is used to make the `json()` method raise a `JSONDecodeError`.
- The test verifies that the JSON parsing error is raised when `response.json()` is called.

## 3. Test Implementation

**File:** `Patient_API_Framework/tests/test_api_exceptions.py`

### Complete Code

```python
import pytest
import requests
from unittest.mock import Mock


def test_patient_api_connection_error(
    patient_api_client,
    monkeypatch
):

    def mock_get(*args, **kwargs):
        raise requests.exceptions.ConnectionError(
            "Unable to connect to server"
        )

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    with pytest.raises(requests.exceptions.ConnectionError):
        patient_api_client.get(
            "/v1/patients",
            params={"page": 1, "limit": 10}
        )


def test_patient_api_timeout(
    patient_api_client,
    monkeypatch
):

    def mock_get(*args, **kwargs):
        raise requests.exceptions.Timeout(
            "Request timed out"
        )

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    with pytest.raises(requests.exceptions.Timeout):
        patient_api_client.get(
            "/v1/patients",
            params={"page": 1, "limit": 10}
        )


def test_patient_api_invalid_json(
    patient_api_client,
    monkeypatch
):

    mock_response = Mock()
    mock_response.status_code = 500

    mock_response.json.side_effect = requests.exceptions.JSONDecodeError(
        "Invalid JSON",
        "<html>Server Error</html>",
        0
    )

    def mock_get(*args, **kwargs):
        return mock_response

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    response = patient_api_client.get("/v1/patients")

    assert response.status_code == 500

    with pytest.raises(requests.exceptions.JSONDecodeError):
        response.json()
```

## 4. Code Explanation

| Code | Purpose |
|---|---|
| `monkeypatch.setattr()` | Temporarily replaces the actual session method with a mock function. |
| `mock_get()` | Simulates the API request behavior. |
| `raise` | Manually raises the expected exception. |
| `pytest.raises()` | Verifies that the expected exception occurs. |
| `Mock()` | Creates a mock response object. |
| `side_effect` | Makes a method raise an exception when called. |
| `status_code = 500` | Sets the simulated HTTP response status. |
| `response.json()` | Attempts to parse the response body as JSON. |

### Important Difference

**Connection Error and Timeout**

Both errors occur during the request. The mock function raises an exception instead of returning a response.

**Invalid JSON**

The request returns a response object first. The exception occurs later, when the client attempts to parse the response using `response.json()`.

## 5. Test Execution

Run the complete test file using:

```bash
pytest Patient_API_Framework/tests/test_api_exceptions.py -v
```

### Actual Test Results

All three tests passed.

| Test Case | Result |
|---|---|
| `test_patient_api_connection_error` | PASSED |
| `test_patient_api_timeout` | PASSED |
| `test_patient_api_invalid_json` | PASSED |

**Execution Summary:**

- Total tests: 3
- Passed: 3
- Failed: 0

Pytest execution output:

```text
test_patient_api_connection_error PASSED
test_patient_api_timeout PASSED
test_patient_api_invalid_json PASSED

3 passed
```

## 6. Limitations of Mocking

These tests verify how the API client handles simulated failures. They do not verify actual server behavior.

- Connection error: Does not confirm whether the real server is reachable.
- Timeout: Does not measure the actual API response time.
- Invalid JSON: Does not confirm that the real server returns malformed JSON.
- HTTP 500: The status code is configured in the mock response, not received from the actual server.

Integration testing is required to verify these scenarios against a real API server.

## 7. Key Takeaways

1. `pytest.raises()` verifies that the expected exception is raised.
2. `raise` can simulate request-level failures.
3. `side_effect` can simulate exceptions from methods such as `response.json()`.
4. Connection errors and timeouts occur during the request.
5. JSON decoding errors occur when parsing the response.
6. Mocking helps test error-handling logic without depending on network availability.
7. Passing mock tests does not guarantee that the real API behaves the same way.

## 8. Day 42 Quiz Results

**Score: 5/5 (100%)**

| Question | Topic | Result |
|---|---|---|
| Q1 | Purpose of `pytest.raises()` | Correct |
| Q2 | Purpose of `side_effect` | Correct |
| Q3 | Purpose of `raise` in mock function | Correct |
| Q4 | Missing expected exception | Correct |
| Q5 | Connection error vs invalid JSON | Correct |

All five questions were answered correctly.

## 9. Suggested Git Commit

```bash
git add .
git commit -m "Added mocked API exception tests"
git push
```

## 10. Day 42 Completion Summary

Completed practical testing for three API failure scenarios:

- Connection error
- Request timeout
- Invalid JSON response

Successfully executed all three tests and completed the quiz with a score of 5/5.

**Day 42: Completed.**