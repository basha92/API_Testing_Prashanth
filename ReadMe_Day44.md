# Day 44: Verifying POST Request Details with Mocking

## 1. Learning Objectives

The goal of Day 44 was to learn how to verify the details of an API POST request using Python's `unittest.mock` and pytest.

By the end of this lesson, I learned how to verify:

1. API request URL.
2. JSON request payload.
3. Request headers.
4. Request timeout.

I also learned how to use `Mock`, `monkeypatch.setattr()`, and `assert_called_once_with()`.

---

## 2. Understanding POST Request Verification

A POST request sends data to an API server, usually to create a new resource.

When testing an API client, it is important to verify that the request contains the correct details before it reaches the server.

For this exercise, I used a mocked POST request instead of sending a real request to the API.

The test verifies four things:

| Item | Expected value |
|---|---|
| URL | `https://api.qaautomationlabs.com/v1/patients` |
| JSON payload | Patient details |
| Headers | Content-Type and Authorization |
| Timeout | Configured API client timeout |

---

## 3. Updating the APIClient POST Method

To support optional request headers, I updated the POST method in `APIClient`.

```python
def post(self, endpoint, data, headers=None):
    url = f"{self.base_url}/{endpoint.lstrip('/')}"
    response = self.session.post(
        url,
        json=data,
        headers=headers,
        timeout=self.TIMEOUT
    )
    return response
```

### Explanation

- `endpoint`: API endpoint to which the request is sent.
- `data`: Patient details passed to the method.
- `headers`: Optional request headers.
- `json=data`: Sends the patient details as a JSON request body.
- `timeout=self.TIMEOUT`: Uses the timeout configured in the API client.
- `return response`: Returns the API response.

The `headers=None` default allows the method to be called without providing custom headers.

---

## 4. Test Script: Verify POST Request Details

**File:** `Patient_API_Framework/tests/test_post_request_details.py`

```python
from unittest.mock import Mock


def test_patient_api_post_request_details(
    patient_api_client,
    monkeypatch
):

    mock_response = Mock()
    mock_response.status_code = 201
    mock_response.json.return_value = {
        "id": 101,
        "name": "David",
        "status": "Created"
    }

    mock_post = Mock(return_value=mock_response)

    monkeypatch.setattr(
        patient_api_client.session,
        "post",
        mock_post
    )

    patient_data = {
        "name": "David",
        "dateOfBirth": "1995-05-20",
        "bloodType": "O+",
        "department": "Cardiology"
    }

    request_headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer test-token"
    }

    patient_api_client.post(
        "/v1/patients",
        data=patient_data,
        headers=request_headers
    )

    mock_post.assert_called_once_with(
        "https://api.qaautomationlabs.com/v1/patients",
        json=patient_data,
        headers=request_headers,
        timeout=patient_api_client.TIMEOUT
    )
```

---

## 5. Understanding the Code

### 5.1 Creating a Mock Response

```python
mock_response = Mock()
mock_response.status_code = 201
mock_response.json.return_value = {
    "id": 101,
    "name": "David",
    "status": "Created"
}
```

This creates a fake API response.

- `status_code = 201` represents a successful resource creation response.
- `json.return_value` defines the JSON body returned when `response.json()` is called.

### 5.2 Creating a Mock POST Method

```python
mock_post = Mock(return_value=mock_response)
```

This creates a mock object that returns the predefined response whenever it is called.

### 5.3 Replacing the Real POST Method

```python
monkeypatch.setattr(
    patient_api_client.session,
    "post",
    mock_post
)
```

This temporarily replaces the real `session.post()` method with the mock.

No actual network request is sent.

Pytest restores the original method after the test.

### 5.4 Defining Patient Data

```python
patient_data = {
    "name": "David",
    "dateOfBirth": "1995-05-20",
    "bloodType": "O+",
    "department": "Cardiology"
}
```

This is the JSON payload passed to the API client.

### 5.5 Defining Request Headers

```python
request_headers = {
    "Content-Type": "application/json",
    "Authorization": "Bearer test-token"
}
```

The headers provide additional information to the API server.

- `Content-Type`: Identifies the request body format as JSON.
- `Authorization`: Provides an authentication token.

These are request headers, not response headers.

### 5.6 Calling the POST Method

```python
patient_api_client.post(
    "/v1/patients",
    data=patient_data,
    headers=request_headers
)
```

This calls the API client's POST method with the patient data and request headers.

The API client passes these values to `session.post()`.

### 5.7 Verifying the Complete Request

```python
mock_post.assert_called_once_with(
    "https://api.qaautomationlabs.com/v1/patients",
    json=patient_data,
    headers=request_headers,
    timeout=patient_api_client.TIMEOUT
)
```

This is the main assertion in the test.

It verifies that the mocked POST method was called:

- Exactly once.
- With the expected URL.
- With the correct JSON payload.
- With the correct request headers.
- With the configured timeout.

If any argument differs, the assertion fails.

---

## 6. Important Concepts Learned

| Concept | Purpose |
|---|---|
| `Mock()` | Creates a mock object. |
| `return_value` | Defines what a mock returns when called. |
| `monkeypatch.setattr()` | Temporarily replaces an existing method or attribute. |
| `json=data` | Sends data as a JSON request body. |
| `headers` | Passes request headers to the API. |
| `timeout` | Sets the maximum wait time for the request. |
| `assert_called_once_with()` | Verifies that a mock was called exactly once with the expected arguments. |

### Request Headers vs Response Headers

**Request headers:**

```python
request_headers = {
    "Content-Type": "application/json"
}
```

These are sent from the client to the server.

**Response headers:**

```python
response.headers
```

These are returned by the server to the client.

---

## 7. Test Execution

**Command:**

```powershell
pytest Patient_API_Framework/tests/test_post_request_details.py -v
```

### Actual Test Result

```text
collected 1 item

Patient_API_Framework/tests/test_post_request_details.py
::test_patient_api_post_request_details PASSED

1 passed in 0.32s
```

**Execution Summary:**

| Metric | Result |
|---|---|
| Total tests | 1 |
| Passed | 1 |
| Failed | 0 |
| Skipped | 0 |
| Execution time | 0.32 seconds |
| Status | PASSED |

HTML report generated:

```text
reports/report_2026-12-30_19-54-17.html
```

---

## 8. Limitations of This Test

This is a mocked test. It verifies the API client's request construction and argument handling.

It does not verify:

1. Whether the real API server accepts the POST request.
2. Whether the server actually creates a patient.
3. Whether the real server returns HTTP 201.
4. Whether the authorization token is valid.
5. Whether the patient data is saved in the database.

These checks require integration or actual API testing.

---

## 9. Day 44 Quiz Results

**Final Score: 4/5 (80%)**

| Question | Topic | Result |
|---|---|---|
| Q1 | `assert_called_once_with()` | Correct |
| Q2 | `data=patient_data` | Correct |
| Q3 | Request headers | Incorrect |
| Q4 | Timeout verification | Correct |
| Q5 | `monkeypatch.setattr()` | Correct |

### Key Learning Point

The main concept to remember is the difference between request headers and response headers.

- Request headers are passed to the API client.
- Response headers are accessed through `response.headers`.

---

## 10. Key Takeaways

By completing Day 44, I learned how to verify the complete set of important POST request arguments using mocking.

I can now check whether my API client sends the expected URL, JSON payload, headers, and timeout without making a real API call.

This builds on the request verification skills learned in Day 43.

**Day 44 Status: Completed**

**Suggested Git Commit Message:**

```text
Added POST request details verification tests
```