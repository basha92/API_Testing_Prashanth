# Day 40: Mocking DELETE Requests in Python API Automation

## 1. Learning Objectives

The goal of Day 40 was to learn how to mock HTTP DELETE requests using Python, Pytest, and `unittest.mock`.

By the end of this lesson, I learned how to:

- Understand the purpose of HTTP DELETE requests.
- Add a DELETE method to a reusable API client.
- Mock DELETE requests using `monkeypatch`.
- Simulate API responses without making real network calls.
- Verify HTTP status codes and response bodies.
- Understand how to handle HTTP 204 No Content responses.

## 2. What Is an HTTP DELETE Request?

An HTTP DELETE request is used to remove a resource from a server.

For example:

```http
DELETE /v1/patients/101
```

This request asks the server to delete the patient with ID 101.

Common HTTP response codes:

| Status Code | Meaning |
|---|---|
| 200 OK | Request succeeded. The response may contain details. |
| 202 Accepted | Request was accepted for processing. |
| 204 No Content | Request succeeded. No response body is returned. |
| 404 Not Found | The requested resource was not found. |

The expected response depends on the API specification.

## 3. Add DELETE Method to APIClient

File: `api_client.py`

I added a reusable DELETE method to the existing APIClient class.

```python
def delete(self, endpoint):
    url = f"{self.base_url}/{endpoint.lstrip('/')}"
    response = self.session.delete(
        url,
        timeout=self.TIMEOUT
    )
    return response
```

### Explanation

- `endpoint`: Specifies the API resource to delete.
- `self.base_url`: Provides the base API URL.
- `self.session.delete()`: Sends the HTTP DELETE request.
- `timeout`: Prevents the request from waiting indefinitely.
- `return response`: Returns the server response to the test.

## 4. Mocking a DELETE Request

File: `Patient_API_Framework/tests/test_mock_delete.py`

```python
from unittest.mock import Mock


def test_mock_patient_delete(patient_api_client, monkeypatch):

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "message": "Patient deleted successfully",
        "id": 101
    }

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

    assert response.status_code == 200
    assert response.json()["id"] == 101
    assert response.json()["message"] == "Patient deleted successfully"
```

## 5. Understanding the Code

### Step 1: Create a Mock Response

```python
mock_response = Mock()
mock_response.status_code = 200
mock_response.json.return_value = {
    "message": "Patient deleted successfully",
    "id": 101
}
```

A mock response object simulates the response received from an API.

Here, I configured it to return:
- HTTP status code: 200
- Patient ID: 101
- Success message: Patient deleted successfully

### Step 2: Create a Mock DELETE Function

```python
def mock_delete(*args, **kwargs):
    return mock_response
```

This function returns the predefined mock response instead of sending a real DELETE request.

### Step 3: Apply Monkeypatch

```python
monkeypatch.setattr(
    patient_api_client.session,
    "delete",
    mock_delete
)
```

`monkeypatch.setattr()` temporarily replaces the original DELETE method with the mock function.

Pytest restores the original method after the test finishes.

### Step 4: Send the DELETE Request

```python
response = patient_api_client.delete(
    "/v1/patients/101"
)
```

The API client calls the mocked DELETE method and receives the predefined response.

No actual network request is made.

### Step 5: Verify the Response

```python
assert response.status_code == 200
assert response.json()["id"] == 101
assert response.json()["message"] == "Patient deleted successfully"
```

These assertions verify:
- The returned HTTP status code.
- The patient ID in the response.
- The success message in the response.

## 6. Handling HTTP 204 No Content

Some DELETE APIs return HTTP 204 when the deletion succeeds.

Unlike HTTP 200, a 204 response does not contain a response body.

Example:

```python
mock_response = Mock()
mock_response.status_code = 204
mock_response.content = b""
```

The test should verify the status code:

```python
assert response.status_code == 204
```

Do not call `response.json()` when the response has no JSON body.

## 7. Test Execution

Run the following command from the project root directory:

```bash
pytest Patient_API_Framework/tests/test_mock_delete.py -v
```

### Test Result

| Test | Result |
|---|---|
| `test_mock_patient_delete` | PASSED |
| Total | 1 passed |
| Failed | 0 |

## 8. Key Concepts Learned

| Concept | Purpose |
|---|---|
| HTTP DELETE | Requests removal of a resource. |
| `Mock()` | Creates a simulated response object. |
| `monkeypatch.setattr()` | Temporarily replaces an existing method. |
| `mock_delete()` | Returns the predefined mock response. |
| `status_code` | Verifies the HTTP response status. |
| `response.json()` | Reads the JSON response body. |
| HTTP 204 | Indicates success without a response body. |

## 9. Limitations of Mock Testing

Mock testing verifies how the API client handles a simulated response. It does not verify the actual server behavior.

This test does not confirm:

- Whether patient 101 exists in the real API.
- Whether the server supports the DELETE endpoint.
- Whether the patient was actually deleted from the database.
- Whether the server returns the expected status code.

These scenarios require integration testing against a suitable test environment.

## 10. Day 40 Summary

Today, I learned how to mock DELETE requests using Pytest and monkeypatch.

I also learned how to:
- Configure a mock response.
- Replace the real DELETE method temporarily.
- Verify response status codes and response data.
- Handle successful DELETE responses with and without a response body.
- Understand the difference between mock testing and actual API testing.

**Day 40 completed successfully.**

Quiz Score: 5/5 (100%)

---

**Suggested Git Commit Message:**

`Added mocked DELETE request test`