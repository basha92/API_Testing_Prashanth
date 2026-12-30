# Day 45: Verifying PUT and PATCH Request Details with Mocking

## 1. Learning Objectives

Today, I learned how to verify PUT and PATCH requests using Python's `unittest.mock`, `Mock`, and Pytest's `monkeypatch`.

The main objectives were:

- Verify the request URL.
- Verify the JSON payload.
- Verify request headers.
- Verify the configured timeout.
- Use `assert_called_once_with()` to check request details.
- Replace real HTTP methods with mock methods during testing.

## 2. APIClient Updates

To support request header verification, the PUT and PATCH methods accept an optional `headers` parameter.

```python
def put(self, endpoint, data, headers=None):
    url = f"{self.base_url}/{endpoint.lstrip('/')}"
    response = self.session.put(
        url,
        json=data,
        headers=headers,
        timeout=self.TIMEOUT
    )
    return response


def patch(self, endpoint, data, headers=None):
    url = f"{self.base_url}/{endpoint.lstrip('/')}"
    response = self.session.patch(
        url,
        json=data,
        headers=headers,
        timeout=self.TIMEOUT
    )
    return response
```

### Key points

- `endpoint`: API resource path.
- `data`: Request payload.
- `headers`: Optional HTTP request headers.
- `json=data`: Sends the payload as JSON.
- `timeout=self.TIMEOUT`: Uses the configured timeout.
- `return response`: Returns the HTTP response object.

## 3. PUT Request Verification

**Test file:** `Patient_API_Framework/tests/test_put_request_details.py`

### Test Code

```python
from unittest.mock import Mock


def test_patient_api_put_request_details(
    patient_api_client,
    monkeypatch
):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "id": 101,
        "name": "David",
        "department": "Neurology"
    }

    mock_put = Mock(return_value=mock_response)

    monkeypatch.setattr(
        patient_api_client.session,
        "put",
        mock_put
    )

    patient_data = {
        "name": "David",
        "dateOfBirth": "1995-05-20",
        "bloodType": "O+",
        "department": "Neurology"
    }

    request_headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer test-token"
    }

    response = patient_api_client.put(
        "/v1/patients/101",
        data=patient_data,
        headers=request_headers
    )

    assert response.status_code == 200

    mock_put.assert_called_once_with(
        "https://api.qaautomationlabs.com/v1/patients/101",
        json=patient_data,
        headers=request_headers,
        timeout=patient_api_client.TIMEOUT
    )
```

### Code Explanation

**1. Create a mock response**

```python
mock_response = Mock()
mock_response.status_code = 200
mock_response.json.return_value = {
    "id": 101,
    "name": "David",
    "department": "Neurology"
}
```

Creates a fake API response with status code 200 and sample JSON data.

**2. Create a mock PUT method**

```python
mock_put = Mock(return_value=mock_response)
```

Creates a mock method that returns the configured fake response.

**3. Replace the real PUT method**

```python
monkeypatch.setattr(
    patient_api_client.session,
    "put",
    mock_put
)
```

Temporarily replaces the real HTTP PUT method with the mock method.

**4. Define the request payload and headers**

```python
patient_data = {
    "name": "David",
    "dateOfBirth": "1995-05-20",
    "bloodType": "O+",
    "department": "Neurology"
}
```

The PUT request uses a full patient representation in this example.

**5. Send the request through APIClient**

```python
response = patient_api_client.put(
    "/v1/patients/101",
    data=patient_data,
    headers=request_headers
)
```

Calls the APIClient PUT method. The mock intercepts the HTTP request.

**6. Verify the request details**

```python
mock_put.assert_called_once_with(
    "https://api.qaautomationlabs.com/v1/patients/101",
    json=patient_data,
    headers=request_headers,
    timeout=patient_api_client.TIMEOUT
)
```

Verifies that the PUT method was called exactly once with the expected:

- URL
- JSON payload
- Request headers
- Timeout

## 4. PATCH Request Verification

**Test file:** `Patient_API_Framework/tests/test_patch_request_details.py`

### Test Code

```python
from unittest.mock import Mock


def test_patient_api_patch_request_details(
    patient_api_client,
    monkeypatch
):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "id": 101,
        "name": "David",
        "department": "Neurology"
    }

    mock_patch = Mock(return_value=mock_response)

    monkeypatch.setattr(
        patient_api_client.session,
        "patch",
        mock_patch
    )

    patient_data = {
        "department": "Neurology"
    }

    request_headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer test-token"
    }

    response = patient_api_client.patch(
        "/v1/patients/101",
        data=patient_data,
        headers=request_headers
    )

    assert response.status_code == 200

    mock_patch.assert_called_once_with(
        "https://api.qaautomationlabs.com/v1/patients/101",
        json=patient_data,
        headers=request_headers,
        timeout=patient_api_client.TIMEOUT
    )
```

### Code Explanation

The PATCH test follows the same approach as the PUT test.

The main difference is the request payload:

```python
patient_data = {
    "department": "Neurology"
}
```

Only the department field is sent because this example uses PATCH to update a selected field.

The mock replaces `session.patch`, and `assert_called_once_with()` verifies the URL, JSON payload, headers, timeout, and call count.

## 5. PUT vs PATCH

| Feature | PUT | PATCH |
|---|---|---|
| Purpose | Replace a resource representation | Update selected fields |
| Payload | Usually full resource | Usually selected fields |
| HTTP method | PUT | PATCH |
| Mock method | mock_put | mock_patch |
| Verification | assert_called_once_with() | assert_called_once_with() |

Note: The exact PUT and PATCH behavior depends on the API specification.

## 6. Important Concepts Learned

| Concept | Purpose |
|---|---|
| `Mock()` | Creates a mock object |
| `return_value` | Defines what a mock returns |
| `monkeypatch.setattr()` | Temporarily replaces an object attribute |
| `json=data` | Sends request data as JSON |
| `headers=request_headers` | Sends request headers |
| `timeout` | Sets the request timeout |
| `assert_called_once_with()` | Verifies one call with exact expected arguments |
| `response.status_code` | Reads the response status code |

### Request Headers vs Response Headers

- `headers=request_headers` sends headers with the HTTP request.
- `response.headers` reads headers returned by the server.

These are different things and should not be confused.

## 7. Running the Tests

Run the PUT test:

```powershell
pytest Patient_API_Framework/tests/test_put_request_details.py -v
```

Run the PATCH test:

```powershell
pytest Patient_API_Framework/tests/test_patch_request_details.py -v
```

Run both tests together:

```powershell
pytest Patient_API_Framework/tests/test_put_request_details.py Patient_API_Framework/tests/test_patch_request_details.py -v
```

**Test execution status:** The commands were provided for execution. Actual test results have not yet been reported.

## 8. Testing Limitations

These tests use mocking. They verify the behavior of the API client, not the actual API server.

They do not verify:

- Whether the real server accepts the PUT or PATCH request.
- Whether the patient record is updated in the database.
- Whether the actual server returns HTTP 200.
- Whether the authorization token is valid.

The endpoint `/v1/patients/101` is used as a hypothetical example in these mocked tests.

## 9. Day 45 Quiz Results

**Final Score: 5/5 (100%)**

| Question | Topic | Result |
|---|---|---|
| Q1 | Verify PUT request arguments | Correct |
| Q2 | PATCH payload | Correct |
| Q3 | Request headers | Correct |
| Q4 | Timeout verification | Correct |
| Q5 | Monkeypatch | Correct |

### Key Takeaways

1. PUT commonly sends a full resource representation, while PATCH commonly sends selected fields.
2. Mocking prevents real HTTP requests during these tests.
3. `monkeypatch.setattr()` temporarily replaces the real HTTP method.
4. `assert_called_once_with()` verifies the exact request arguments and call count.
5. Request URL, JSON payload, headers, and timeout can all be verified in one test.

## 10. Suggested Git Commit

```bash
git add .
git commit -m "Added PUT and PATCH request details verification tests"
git push
```

---

**Day 45 completed:** Learned to verify PUT and PATCH request details using Mock and Pytest.