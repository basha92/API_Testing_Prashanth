# Day 47: Negative Testing of API Response JSON

## 1. Learning Objectives

Today, I learned how to test invalid API response data using pytest and Python's `unittest.mock`.

The main objectives were:

- Detect missing fields in an API response.
- Detect incorrect field values.
- Detect unexpected fields in a response.
- Understand how `pytest.raises()` works.
- Convert intentionally failing negative tests into passing tests.

## 2. What Is Negative Testing?

Negative testing checks whether a system can detect invalid data or unexpected conditions.

For API response validation, a successful HTTP status code does not always mean the response data is correct.

For example, an API may return HTTP 200 but still contain:

- Missing required fields.
- Incorrect field values.
- Unexpected fields.

These conditions must also be tested.

## 3. Understanding pytest.raises()

In pytest, `pytest.raises()` checks whether a specific exception occurs.

Example:

```python
import pytest

with pytest.raises(AssertionError):
    assert "department" in response_data
```

**How it works:**

- If the assertion raises `AssertionError`, the test passes.
- If the assertion does not raise `AssertionError`, the test fails.
- Pytest reports `DID NOT RAISE` when the expected exception does not occur.

This helps us test whether invalid response data triggers the expected validation error.

## 4. Test Scenario 1: Missing Response Fields

**Objective:** Verify that the test detects a missing required field in the API response.

**Mock response:**

```python
mock_response.json.return_value = {
    "id": 101,
    "name": "David"
}
```

The response does not contain the required `department` field.

**Test file:** `test_missing_response_fields.py`

```python
from unittest.mock import Mock
import pytest

def test_patient_response_missing_department(
    patient_api_client,
    monkeypatch
):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "id": 101,
        "name": "David"
    }

    mock_get = Mock(return_value=mock_response)

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    response = patient_api_client.get("/v1/patients/101")

    assert response.status_code == 200

    response_data = response.json()

    with pytest.raises(AssertionError):
        assert "department" in response_data
```

**Expected result:**

The test should detect that `department` is missing and raise an `AssertionError` inside `pytest.raises()`.

**Actual result:** PASSED.

## 5. Test Scenario 2: Incorrect Response Values

**Objective:** Verify that the test detects an incorrect value in an API response.

**Mock response:**

```python
mock_response.json.return_value = {
    "id": 101,
    "name": "David",
    "department": "Cardiology"
}
```

The expected department is `Neurology`, but the mock response contains `Cardiology`.

**Test file:** `test_incorrect_response_values.py`

```python
from unittest.mock import Mock
import pytest

def test_incorrect_response_values(
    patient_api_client,
    monkeypatch
):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "id": 101,
        "name": "David",
        "department": "Cardiology"
    }

    mock_get = Mock(return_value=mock_response)

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    response = patient_api_client.get("/v1/patients/101")

    assert response.status_code == 200

    response_data = response.json()

    with pytest.raises(AssertionError):
        assert response_data["department"] == "Neurology"
```

**Expected result:**

The test should detect that the actual department value does not match the expected value.

**Actual result:** PASSED.

## 6. Test Scenario 3: Unexpected Response Fields

**Objective:** Verify that the test detects additional fields when the response contract requires an exact set of fields.

**Mock response:**

```python
mock_response.json.return_value = {
    "id": 101,
    "name": "David",
    "department": "Cardiology",
    "age": 31
}
```

The expected response contains only `id`, `name`, and `department`. The mock response also contains an unexpected `age` field.

**Test file:** `test_unexpected_response_fields.py`

```python
from unittest.mock import Mock
import pytest

def test_patient_response_unexpected_field(
    patient_api_client,
    monkeypatch
):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "id": 101,
        "name": "David",
        "department": "Cardiology",
        "age": 31
    }

    mock_get = Mock(return_value=mock_response)

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    response = patient_api_client.get("/v1/patients/101")

    assert response.status_code == 200

    expected_response = {
        "id": 101,
        "name": "David",
        "department": "Cardiology"
    }

    with pytest.raises(AssertionError):
        assert response.json() == expected_response
```

**Expected result:**

The dictionary comparison should detect the additional `age` field and raise an `AssertionError`.

**Actual result:** PASSED.

**Important:** Exact dictionary comparison is appropriate only when the API contract does not allow additional fields. If extra fields are allowed, validate only the required fields instead.

## 7. Test Execution

Executed all three test files together:

```powershell
pytest Patient_API_Framework/tests/test_missing_response_fields.py Patient_API_Framework/tests/test_incorrect_response_values.py Patient_API_Framework/tests/test_unexpected_response_fields.py -v
```

### Actual execution results

| Test scenario | Result |
|---|---|
| Missing response field | PASSED |
| Incorrect response value | PASSED |
| Unexpected response field | PASSED |

**Final terminal output:**

```text
collected 3 items

test_missing_response_fields.py
::test_patient_response_missing_department PASSED

test_incorrect_response_values.py
::test_incorrect_response_values PASSED

test_unexpected_response_fields.py
::test_patient_response_unexpected_field PASSED

3 passed in 0.77s
```

**HTML report:**

`reports/report_2027-01-01_21-08-15.html`

## 8. Key Learnings

| Concept | Learning |
|---|---|
| Missing fields | Use `assert "field" in response_data` to check whether a key exists. |
| Incorrect values | Use `assert response_data["field"] == expected_value` to verify a field value. |
| Unexpected fields | Compare dictionaries to detect additional or missing keys when an exact response is required. |
| pytest.raises() | Checks whether the expected exception occurs. |
| HTTP 200 | Does not guarantee that the response body contains valid data. |
| Mock responses | Allow us to test response-validation behavior without depending on the actual API server. |

### Important distinction

These tests demonstrate how pytest handles expected assertion failures. They do not yet implement a reusable production response-validation function.

A future improvement is to create reusable validation functions and test those functions independently.

## 9. Day 47 Quiz Results

**Score: 4/5 (80%)**

| Question | Result |
|---|---|
| Checking whether a response key exists | Correct |
| Behavior when a required key is missing | Correct |
| Detecting an incorrect field value | Incorrect |
| Checking the number of response fields | Correct |
| HTTP 200 and response body correctness | Correct |

**Concept to revisit:**

To verify an incorrect field value, compare the actual value against the expected value:

```python
assert response_data["department"] == "Neurology"
```

Checking only whether the key exists does not verify its value.

## 10. Day 47 Completion Summary

- [x] Created a test for missing response fields.
- [x] Created a test for incorrect response values.
- [x] Created a test for unexpected response fields.
- [x] Learned how to use `pytest.raises()`.
- [x] Converted three intentionally failing tests into passing negative tests.
- [x] Executed all three tests together.
- [x] Achieved 3/3 passing tests.
- [x] Completed the quiz with 80%.

**Overall takeaway:**

API testing should validate both the HTTP response and the response body. Negative testing helps identify invalid, incomplete, or unexpected response data that a simple status-code check may miss.

---

**Suggested Git commit message:**

`Added negative API response validation tests using pytest.raises()`