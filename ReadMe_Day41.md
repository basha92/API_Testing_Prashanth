# Day 41: Parameterized Mocking for DELETE Requests

## 1. Learning Objectives

The goal of Day 41 was to learn how to use `pytest.mark.parametrize()` with mocked DELETE requests.

By the end of this lesson, I learned how to:

- Test multiple DELETE response scenarios using one test function.
- Mock different HTTP status codes.
- Verify response status codes and response bodies.
- Use `monkeypatch.setattr()` to replace the real DELETE method.
- Understand the difference between mocked testing and actual API testing.

## 2. What Is Parameterized Testing?

Parameterized testing allows us to run the same test function with different input values.

Instead of writing separate test functions for HTTP 200, 404, and 500 responses, we can use `pytest.mark.parametrize()` to test all three scenarios in one function.

### Scenarios covered

| HTTP Status | Scenario | Mock Response |
|---|---|---|
| 200 | Successful deletion | Patient deleted successfully |
| 404 | Patient not found | Patient not found |
| 500 | Internal server error | Internal server error |

The expected status codes and response bodies are examples for this exercise. Actual API behavior must follow the API specification.

## 3. Test File

**File:** `Patient_API_Framework/tests/test_mock_delete_scenarios.py`

### Complete Code

```python
import pytest
from unittest.mock import Mock


@pytest.mark.parametrize(
    "status_code, response_body",
    [
        (
            200,
            {
                "message": "Patient deleted successfully",
                "id": 101
            }
        ),
        (
            404,
            {
                "error": "Patient not found"
            }
        ),
        (
            500,
            {
                "error": "Internal server error"
            }
        )
    ]
)
def test_mock_patient_delete_scenarios(
    patient_api_client,
    monkeypatch,
    status_code,
    response_body
):

    mock_response = Mock()
    mock_response.status_code = status_code
    mock_response.json.return_value = response_body

    def mock_delete(*args, **kwargs):
        return mock_response

    monkeypatch.setattr(
        patient_api_client.session,
        "delete",
        mock_delete
    )

    response = patient_api_client.delete(
        "/v1/patients/101"
    )

    assert response.status_code == status_code
    assert response.json() == response_body
```

## 4. Code Explanation

### A. Importing libraries

```python
import pytest
from unittest.mock import Mock
```

- `pytest`: Provides the parameterization feature.
- `Mock`: Creates a fake response object without making an actual API request.

### B. Parameterizing the test

```python
@pytest.mark.parametrize(
    "status_code, response_body",
    [
        (200, {...}),
        (404, {...}),
        (500, {...})
    ]
)
```

This provides three sets of input values to the same test function.

Pytest runs the function once for each set.

### C. Creating the mock response

```python
mock_response = Mock()
mock_response.status_code = status_code
mock_response.json.return_value = response_body
```

This creates a fake API response.

- `status_code` defines the HTTP status returned by the mock.
- `json.return_value` defines the response body returned when `response.json()` is called.

### D. Creating the mock DELETE function

```python
def mock_delete(*args, **kwargs):
    return mock_response
```

This function returns the predefined mock response instead of sending a real DELETE request.

### E. Applying monkeypatch

```python
monkeypatch.setattr(
    patient_api_client.session,
    "delete",
    mock_delete
)
```

This temporarily replaces the session's real DELETE method with our mock function.

Pytest restores the original method after the test finishes.

### F. Sending the DELETE request

```python
response = patient_api_client.delete(
    "/v1/patients/101"
)
```

The API client calls the patched DELETE method and receives the mock response.

The patient endpoint is a hypothetical example for this exercise.

### G. Verifying the response

```python
assert response.status_code == status_code
assert response.json() == response_body
```

These assertions verify:

1. The returned status code matches the configured status code.
2. The returned response body matches the expected mock response body.

## 5. Important Concepts Learned

| Concept | Purpose |
|---|---|
| `pytest.mark.parametrize()` | Runs one test with multiple input sets |
| `Mock()` | Creates a fake response object |
| `status_code` | Defines the mock HTTP status |
| `json.return_value` | Defines the mock JSON response |
| `monkeypatch.setattr()` | Temporarily replaces a method |
| `assert` | Verifies expected results |

## 6. Test Execution

Run the following command from the project root:

```bash
pytest Patient_API_Framework/tests/test_mock_delete_scenarios.py -v
```

### Expected Test Results

| Test Scenario | Expected Result |
|---|---|
| HTTP 200 | PASS |
| HTTP 404 | PASS |
| HTTP 500 | PASS |
| Total | 3 test cases |

**Note:** These are expected results. Record the actual results after running the test locally.

## 7. Limitations of Mocked DELETE Testing

Mocked testing verifies how the API client handles predefined responses. It does not verify actual server behavior.

This test does not confirm:

- Whether the patient exists on the server.
- Whether the DELETE endpoint is supported by the actual API.
- Whether the patient is deleted from the database.
- Whether the server returns the expected status codes.
- Whether the actual server response body matches the API contract.

Actual API integration testing is required to verify these behaviors.

## 8. Key Takeaways

- Parameterization helps reduce duplicate test code.
- One test function can cover multiple response scenarios.
- Mocking avoids real network calls during the test.
- Assertions verify the API client's handling of mocked responses.
- Mocked tests and integration tests serve different purposes.

## 9. Day 41 Quiz Results

**Score: 5/5 (100%)**

| Question | Topic | Result |
|---|---|---|
| Q1 | Purpose of parameterization | Correct |
| Q2 | Mock response body | Correct |
| Q3 | `monkeypatch.setattr()` | Correct |
| Q4 | Response body assertion | Correct |
| Q5 | Multiple DELETE scenarios | Correct |

## 10. Summary

Day 41 focused on parameterized mocking for DELETE requests.

I learned how to test success and error response scenarios using one reusable test function. I also gained a better understanding of how pytest, Mock, and monkeypatch work together in API automation.

**Day 41 Status: Completed**

### Suggested Git Commit

```bash
git add Patient_API_Framework/tests/test_mock_delete_scenarios.py
git commit -m "Added parameterized mock DELETE tests"
git push
```