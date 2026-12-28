# Day 39: Mocking PUT and PATCH Requests

## 1. Learning Objectives

Learn how to mock PUT and PATCH requests using Python, pytest, and `monkeypatch`.

By the end of this lesson, I learned how to:
- Understand the difference between PUT and PATCH.
- Add PUT and PATCH methods to a reusable API client.
- Mock PUT and PATCH requests using `unittest.mock.Mock`.
- Verify request payloads.
- Validate mocked API responses.

## 2. PUT vs PATCH

| HTTP Method | Purpose | Typical Request Payload |
|---|---|---|
| PUT | Replaces the resource representation | Full resource data |
| PATCH | Updates selected fields of a resource | Only the fields to update |

*Note: Actual behavior depends on the API contract.*

## 3. Adding PUT and PATCH Methods to APIClient

Both methods follow the same structure as the existing POST method.

```python
def put(self, endpoint, data):
    url = f"{self.base_url}/{endpoint.lstrip('/')}"
    response = self.session.put(
        url,
        json=data,
        timeout=self.TIMEOUT
    )
    return response


def patch(self, endpoint, data):
    url = f"{self.base_url}/{endpoint.lstrip('/')}"
    response = self.session.patch(
        url,
        json=data,
        timeout=self.TIMEOUT
    )
    return response
```

The `data` parameter accepts the request payload. The `json=data` argument sends that payload as JSON through the Requests session.

## 4. Mocking a PUT Request

**File:** `Patient_API_Framework/tests/test_mock_update.py`

```python
from unittest.mock import Mock


def test_mock_patient_put(patient_api_client, monkeypatch):

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "id": 101,
        "name": "David",
        "department": "Neurology",
        "status": "Updated"
    }

    patient_data = {
        "name": "David",
        "dateOfBirth": "1995-05-20",
        "bloodType": "O+",
        "department": "Neurology"
    }

    def mock_put(*args, **kwargs):
        assert kwargs["json"] == patient_data
        return mock_response

    monkeypatch.setattr(
        patient_api_client.session,
        "put",
        mock_put
    )

    response = patient_api_client.put(
        "/v1/patients/101",
        data=patient_data
    )

    assert response.status_code == 200
    assert response.json()["name"] == "David"
    assert response.json()["department"] == "Neurology"
    assert response.json()["status"] == "Updated"
```

### Key Verifications

- Verify that the complete patient payload is sent.
- Verify the mocked response status code.
- Verify the returned patient details.

## 5. Mocking a PATCH Request

**File:** `Patient_API_Framework/tests/test_mock_patch.py`

```python
from unittest.mock import Mock


def test_mock_patient_patch(patient_api_client, monkeypatch):

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "id": 101,
        "name": "David",
        "department": "Neurology",
        "status": "Updated"
    }

    patient_data = {
        "department": "Neurology"
    }

    def mock_patch(*args, **kwargs):
        assert kwargs["json"] == patient_data
        return mock_response

    monkeypatch.setattr(
        patient_api_client.session,
        "patch",
        mock_patch
    )

    response = patient_api_client.patch(
        "/v1/patients/101",
        data=patient_data
    )

    assert response.status_code == 200
    assert response.json()["department"] == "Neurology"
    assert response.json()["status"] == "Updated"
```

### Key Verifications

- Verify that only the department field is sent in the PATCH request.
- Verify the mocked response status code.
- Verify the updated department in the response.

## 6. Important Concepts Learned

| Concept | Purpose |
|---|---|
| `Mock()` | Creates a mock response object. |
| `status_code` | Defines the HTTP status code of the mock response. |
| `json.return_value` | Defines the JSON data returned by the mock response. |
| `monkeypatch.setattr()` | Temporarily replaces the real session method with a mock function. |
| `kwargs["json"]` | Accesses the JSON payload passed to the session method. |
| `pytest` assertions | Verify request payloads and response data. |

## 7. Running the Tests

Run the PUT test:

```bash
pytest Patient_API_Framework/tests/test_mock_update.py -v
```

Run the PATCH test:

```bash
pytest Patient_API_Framework/tests/test_mock_patch.py -v
```

## 8. Test Results

| Test Case | Result |
|---|---|
| `test_mock_patient_put` | PASSED |
| `test_mock_patient_patch` | PASSED |

**Total: 2 passed, 0 failed**

## 9. Important Note About Mocking

These tests verify the API client's request handling and its interaction with mocked responses.

They do not verify whether the actual patient API supports PUT or PATCH, or whether the server updates patient records correctly.

The endpoint used in these examples is a practice example and should be checked against the actual API documentation before real API testing.

## 10. Key Takeaways

1. PUT usually replaces the resource representation.
2. PATCH usually updates selected fields.
3. Both methods can be tested without making real network requests.
4. Request payload verification confirms what the API client sends.
5. Response assertions confirm how the API client handles the returned response.
6. `monkeypatch` restores the original method after the test.

**Day 39 completed: Mocking PUT and PATCH Requests.**