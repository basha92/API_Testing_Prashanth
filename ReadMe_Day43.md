# Day 43: Verifying API Request Details with Mocking

## 1. Learning Objectives

On Day 43, I learned how to verify the details of an API request using `unittest.mock`.

The main objectives were:

- Verify the URL sent by the API client.
- Verify query parameters.
- Verify the configured request timeout.
- Understand how `Mock` records method calls.
- Use `assert_called_once_with()` to verify exact request arguments.

## 2. What Is Request Verification?

When testing an API client, it is important to check not only the response but also the request sent by the client.

For example, when retrieving patient records, the client should send:

- Correct endpoint URL.
- Correct pagination parameters.
- Correct timeout value.

Mocking allows us to verify these details without making an actual network request.

## 3. Understanding Mock

`Mock` is available in Python's `unittest.mock` module.

It can replace a real method during testing and record how that method was called.

Example:

```python
from unittest.mock import Mock

mock_get = Mock()
```

The mock object records:

- Whether it was called.
- How many times it was called.
- Positional arguments.
- Keyword arguments.

We can use this information to verify the API client's behavior.

## 4. Test Implementation

**File:** `Patient_API_Framework/tests/test_request_details.py`

### Complete test code

```python
from unittest.mock import Mock


def test_patient_api_get_request_details(
    patient_api_client,
    monkeypatch
):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "data": []
    }

    mock_get = Mock(return_value=mock_response)

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    patient_api_client.get(
        "/v1/patients",
        params={"page": 1, "limit": 10}
    )

    mock_get.assert_called_once_with(
        "https://api.qaautomationlabs.com/v1/patients",
        params={"page": 1, "limit": 10},
        headers=None,
        timeout=patient_api_client.TIMEOUT
    )
```

## 5. Explanation of the Code

### A. Create a mock response

```python
mock_response = Mock()
mock_response.status_code = 200
mock_response.json.return_value = {
    "data": []
}
```

Creates a fake response with HTTP 200 and an empty data list.

### B. Create a mock GET method

```python
mock_get = Mock(return_value=mock_response)
```

Creates a mock method that returns the predefined response whenever it is called.

It also records the arguments passed to it.

### C. Replace the real GET method

```python
monkeypatch.setattr(
    patient_api_client.session,
    "get",
    mock_get
)
```

Temporarily replaces the real Requests session GET method with the mock.

This prevents the test from making an actual network request.

Pytest restores the original method after the test.

### D. Call the API client

```python
patient_api_client.get(
    "/v1/patients",
    params={"page": 1, "limit": 10}
)
```

Calls the reusable API client with the patient endpoint and pagination parameters.

### E. Verify the request

```python
mock_get.assert_called_once_with(
    "https://api.qaautomationlabs.com/v1/patients",
    params={"page": 1, "limit": 10},
    headers=None,
    timeout=patient_api_client.TIMEOUT
)
```

Checks that:

1. The GET method was called exactly once.
2. The correct URL was passed.
3. The correct query parameters were passed.
4. The expected headers argument was passed.
5. The configured timeout was passed.

The assertion checks the complete set of expected arguments.

## 6. Important Concepts

| Concept | Purpose |
|---|---|
| `Mock()` | Creates a mock object that records calls |
| `return_value` | Defines what the mock returns |
| `monkeypatch.setattr()` | Temporarily replaces a method |
| `assert_called_once_with()` | Checks call count and exact arguments |
| `params` | Passes query parameters |
| `timeout` | Sets the maximum wait time for the request |
| `headers` | Passes HTTP request headers |

## 7. Test Execution

Run the following command from the project root:

```bash
pytest Patient_API_Framework/tests/test_request_details.py -v
```

### Actual Test Result

**Execution date:** 29 December 2026

| Test | Result |
|---|---|
| `test_patient_api_get_request_details` | PASSED |

**Pytest summary:**

```text
collected 1 item

Patient_API_Framework/tests/test_request_details.py
::test_patient_api_get_request_details PASSED

1 passed in 0.29s
```

**Result:** 1 passed, 0 failed.

## 8. Issue Encountered and Resolution

During the first execution, the test failed because the expected arguments did not include `headers=None`.

The actual API client call included:

```python
headers=None
```

But the expected call did not include it.

The assertion failed because `assert_called_once_with()` checks all arguments.

**Resolution:** Added `headers=None` to the expected call.

After updating the assertion, the test passed successfully.

This exercise showed how exact call verification can identify differences between expected and actual request arguments.

## 9. Limitations

This is a mocked unit test. It verifies the behavior of the API client, not the actual API server.

It does not verify:

- Whether the real API endpoint is available.
- Whether the server accepts the query parameters.
- Whether the server responds within the configured timeout.
- Whether the server returns HTTP 200.
- Whether patient records are retrieved from the database.

These behaviors require integration testing against the actual API.

## 10. Day 43 Quiz Results

| Question | Result |
|---|---|
| Purpose of `kwargs` | Correct |
| Purpose of `call_args` | Correct |
| Timeout verification | Correct |
| Incorrect URL assertion | Correct |
| Purpose of `assert_called_once_with()` | Correct |

**Final score: 5/5 (100%)**

## 11. Key Takeaways

- Learned to verify API request details using mocking.
- Verified URL construction and query parameters.
- Verified the configured timeout value.
- Learned how `Mock` records method calls.
- Used `assert_called_once_with()` for exact request verification.
- Resolved an assertion failure caused by an additional `headers=None` argument.

## 12. Suggested Git Commit

```bash
git add .
git commit -m "Added API request details verification tests"
git push
```

**Day 43 Status: Completed**

Practical test: 1 passed.

Quiz: 5/5 (100%).