# Day 46: Verifying PUT and PATCH Response JSON Bodies

## 1. Learning Objectives

Today, I learned how to verify API response JSON bodies for PUT and PATCH requests using Python, pytest, and `unittest.mock`.

Key objectives:

- Create mocked API responses.
- Configure JSON response data using `mock_response.json.return_value`.
- Verify the complete response JSON body.
- Verify individual fields in the response.
- Handle missing JSON keys.
- Understand the difference between request payload and response body.

## 2. Concepts Learned

### Mock response JSON

We can configure a mocked response to return a specific JSON dictionary:

```python
mock_response = Mock()
mock_response.status_code = 200

mock_response.json.return_value = {
    "id": 101,
    "name": "David",
    "department": "Neurology"
}
```

When `response.json()` is called, it returns the dictionary defined in `return_value`.

### Three ways to verify response JSON

**A. Verify the complete response body**

```python
assert response.json() == expected_response
```

This checks whether the complete response matches the expected dictionary.

**B. Verify an individual field**

```python
assert response.json()["department"] == "Neurology"
```

This checks only the department field.

**C. Verify multiple fields**

```python
response_data = response.json()

assert response_data["id"] == 101
assert response_data["name"] == "David"
assert response_data["department"] == "Neurology"
```

This checks each field separately.

### Missing JSON keys

Accessing a key that does not exist raises a `KeyError`.

```python
response_data = {"name": "David"}

assert response_data["department"] == "Neurology"
```

This raises:

```text
KeyError: 'department'
```

## 3. PUT Response Body Verification

**File:** `Patient_API_Framework/tests/test_put_response_body.py`

```python
from unittest.mock import Mock


def test_patient_api_put_response_body(
    patient_api_client,
    monkeypatch
):
    # Arrange: Create a mock response
    mock_response = Mock()

    mock_response.status_code = 200

    expected_response = {
        "id": 101,
        "name": "David",
        "department": "Neurology"
    }

    mock_response.json.return_value = expected_response

    # Replace the actual PUT method
    mock_put = Mock(return_value=mock_response)

    monkeypatch.setattr(
        patient_api_client.session,
        "put",
        mock_put
    )

    # Request payload
    patient_data = {
        "name": "David",
        "department": "Neurology"
    }

    # Act: Send PUT request through APIClient
    response = patient_api_client.put(
        "/v1/patients/101",
        data=patient_data
    )

    # Assert: Verify status code
    assert response.status_code == 200

    # Assert: Verify complete JSON response
    assert response.json() == expected_response

    # Assert: Verify individual fields
    response_data = response.json()

    assert response_data["id"] == 101
    assert response_data["name"] == "David"
    assert response_data["department"] == "Neurology"
```

### PUT test explanation

1. Created a mocked response.
2. Set the response status code to `200`.
3. Configured the expected JSON response.
4. Replaced `session.put` with a mock using `monkeypatch`.
5. Sent a PUT request through the API client.
6. Verified the status code.
7. Verified the complete response body.
8. Verified individual response fields.

## 4. PATCH Response Body Verification

**File:** `Patient_API_Framework/tests/test_patch_response_body.py`

```python
from unittest.mock import Mock


def test_patient_api_patch_response_body(
    patient_api_client,
    monkeypatch
):
    # Arrange: Create a mock response
    mock_response = Mock()

    mock_response.status_code = 200

    expected_response = {
        "id": 101,
        "name": "David",
        "department": "Neurology"
    }

    mock_response.json.return_value = expected_response

    # Replace the actual PATCH method
    mock_patch = Mock(return_value=mock_response)

    monkeypatch.setattr(
        patient_api_client.session,
        "patch",
        mock_patch
    )

    # Request payload
    patient_data = {
        "department": "Neurology"
    }

    # Act: Send PATCH request through APIClient
    response = patient_api_client.patch(
        "/v1/patients/101",
        data=patient_data
    )

    # Assert: Verify status code
    assert response.status_code == 200

    # Assert: Verify complete JSON response
    assert response.json() == expected_response

    # Assert: Verify individual fields
    response_data = response.json()

    assert response_data["id"] == 101
    assert response_data["name"] == "David"
    assert response_data["department"] == "Neurology"
```

### PATCH test explanation

1. Created a mocked response.
2. Set the response status code to `200`.
3. Configured the expected JSON response.
4. Replaced `session.patch` with a mock using `monkeypatch`.
5. Sent a PATCH request through the API client.
6. Verified the status code.
7. Verified the complete response body.
8. Verified individual response fields.

## 5. Difference Between PUT and PATCH

| PUT | PATCH |
|---|---|
| Used for full resource updates. | Used for partial resource updates. |
| Request may contain the full resource representation. | Request contains selected fields to update. |
| Response may return the updated resource. | Response may return the updated resource or another contract-defined response. |

In both cases, the response body must be verified against the API specification.

## 6. Test Execution

### PATCH test command

```bash
pytest Patient_API_Framework/tests/test_patch_response_body.py -v
```

**Actual result:**

```text
1 passed in 0.53s
```

The PATCH response-body test passed.

The HTML report was generated at:

```text
reports/report_2027-01-01_20-25-55.html
```

**PUT test:** The test code was prepared, but its execution result has not yet been recorded.

## 7. Important Learning Points

- `Mock()` creates a simulated object for testing.
- `return_value` defines what a mocked method returns.
- `mock_response.json.return_value` defines the JSON response body.
- `assert response.json() == expected_response` verifies the complete response.
- Dictionary key access allows verification of individual fields.
- Accessing a missing dictionary key raises `KeyError`.
- `monkeypatch` temporarily replaces the real session method with a mock.
- A mocked test verifies client-side behavior. It does not verify actual server processing or database updates.

## 8. Day 46 Quiz Results

**Score: 5/5 (100%)**

Topics covered:

1. Purpose of `mock_response.json.return_value`.
2. Complete JSON body verification.
3. Individual response field verification.
4. Handling missing dictionary keys.
5. Understanding mocked JSON responses.

## 9. Day 46 Summary

Today, I learned to verify JSON response bodies for PUT and PATCH requests using Mock and pytest.

I can now verify both complete JSON responses and individual response fields. I also learned how to identify missing keys and understand the role of mocked response data in API testing.

**Next topic:** Day 47 - Testing response JSON for missing fields, incorrect values, and unexpected data.