# Day 48: Building Reusable API Response Validation Functions

## 1. Learning Objective

The objective of Day 48 was to build reusable API response validation functions using Python and pytest.

Instead of writing the same validation logic inside every test case, we created separate functions that can be reused across multiple API tests.

### Topics Covered
- Creating reusable validation functions.
- Checking required response fields.
- Validating expected field values.
- Detecting unexpected response fields.
- Testing positive and negative scenarios using pytest.
- Using `pytest.raises()` to verify expected exceptions.

---

## 2. Project Structure

```text
Patient_API_Framework/
│
├── utils/
│   ├── __init__.py
│   └── response_validator.py
│
└── tests/
    └── test_response_validator.py
```

---

## 3. Reusable Response Validation Functions

File: `utils/response_validator.py`

### 3.1 Validate Required Fields

This function checks whether all required fields exist in the API response.

```python
def validate_required_fields(response_data, required_fields):
    missing_fields = [
        field
        for field in required_fields
        if field not in response_data
    ]

    assert not missing_fields, (
        f"Missing required fields: {missing_fields}"
    )
```

**How it works:**

- Iterates through the required fields.
- Identifies fields missing from the response.
- Raises an `AssertionError` if any required field is missing.
- Passes when all required fields are present.

### 3.2 Validate Expected Field Values

This function checks whether the actual response values match the expected values.

```python
def validate_field_values(response_data, expected_values):
    for field, expected_value in expected_values.items():
        assert response_data.get(field) == expected_value, (
            f"Incorrect value for '{field}'. "
            f"Expected: {expected_value}, "
            f"Actual: {response_data.get(field)}"
        )
```

**How it works:**

- Iterates through the expected field-value pairs.
- Compares each expected value with the actual response value.
- Raises an `AssertionError` when a value does not match.

### 3.3 Validate Unexpected Fields

This function identifies additional fields that are not part of the allowed field list.

```python
def validate_no_unexpected_fields(response_data, allowed_fields):

    unexpected_fields = [
        field
        for field in response_data
        if field not in allowed_fields
    ]

    assert not unexpected_fields, (
        f"Unexpected fields found: {unexpected_fields}"
    )
```

**How it works:**

- Iterates through the response fields.
- Checks whether each field exists in the allowed field list.
- Identifies unexpected fields.
- Raises an `AssertionError` if extra fields are present.

**Note:** Use this validation only when the API contract does not permit additional response fields.

---

## 4. Test Implementation

File: `tests/test_response_validator.py`

The following six test scenarios were implemented.

### Test 1: Required Fields Present

**Objective:** Verify that validation passes when all required fields exist.

Test data:

```python
response_data = {
    "id": 101,
    "name": "David",
    "department": "Neurology"
}

required_fields = ["id", "name", "department"]
```

Expected result: Validation passes without an exception.

### Test 2: Required Field Missing

**Objective:** Verify that the function detects a missing required field.

Test data:

```python
response_data = {
    "id": 101,
    "name": "David"
}

required_fields = ["id", "name", "department"]
```

Expected result: An `AssertionError` is raised because `department` is missing.

The test uses:

```python
with pytest.raises(AssertionError):
    validate_required_fields(response_data, required_fields)
```

### Test 3: Expected Field Values

**Objective:** Verify that validation passes when actual values match expected values.

Test data:

```python
response_data = {
    "id": 101,
    "name": "David",
    "department": "Neurology"
}

expected_values = {
    "name": "David",
    "department": "Neurology"
}
```

Expected result: Validation passes.

### Test 4: Incorrect Field Values

**Objective:** Verify that the function detects incorrect response values.

Test data:

```python
response_data = {
    "id": 101,
    "name": "David",
    "department": "Cardiology"
}

expected_values = {
    "name": "David",
    "department": "Neurology"
}
```

Expected result: An `AssertionError` is raised because the actual department does not match the expected department.

### Test 5: No Unexpected Fields

**Objective:** Verify that validation passes when all response fields are allowed.

Test data:

```python
response_data = {
    "id": 101,
    "name": "David",
    "department": "Neurology"
}

allowed_fields = ["id", "name", "department"]
```

Expected result: Validation passes without an exception.

### Test 6: Unexpected Field Present

**Objective:** Verify that the function detects additional fields in the response.

Test data:

```python
response_data = {
    "id": 101,
    "name": "David",
    "department": "Neurology",
    "age": 31
}

allowed_fields = ["id", "name", "department"]
```

Expected result: An `AssertionError` is raised because `age` is not an allowed field.

---

## 5. Test Execution

Command:

```bash
pytest Patient_API_Framework/tests/test_response_validator.py -v
```

### Actual Test Results

| Test Scenario | Result |
|---|---|
| Required fields present | PASSED |
| Required field missing | PASSED |
| Expected field values | PASSED |
| Incorrect field values | PASSED |
| No unexpected fields | PASSED |
| Unexpected field present | PASSED |

**Final execution result:**

```text
collected 6 items

test_required_fields_present PASSED
test_required_field_missing PASSED
test_expected_field_values PASSED
test_incorrect_field_values PASSED
test_no_unexpected_fields PASSED
test_unexpected_field_present PASSED

6 passed in 0.96s
```

### HTML Test Report

- Report generated successfully.
- Location: `reports/report_2027-01-01_23-51-31.html`

---

## 6. Day 48 Quiz Results

| Question | Topic | Result |
|---|---|---|
| Q1 | Purpose of reusable functions | Correct |
| Q2 | Identifying unexpected fields | Correct |

**Final score: 2/2 (100%)**

---

## 7. Key Learnings

1. Reusable functions help avoid duplicate validation logic across test cases.
2. List comprehensions can identify missing and unexpected fields.
3. Dictionary methods such as `.items()` help validate multiple expected values.
4. `assert` statements can verify response conditions.
5. `pytest.raises()` helps verify that the expected exception is raised.
6. Negative tests can pass when the validation function correctly detects invalid data.
7. API response validation should follow the API contract.

---

## 8. Practical Application

These reusable validation functions can be used across different API operations:

- **GET:** Validate retrieved patient details.
- **POST:** Validate newly created patient responses.
- **PUT:** Validate updated patient records.
- **PATCH:** Validate partially updated patient details.

This approach makes the test framework easier to maintain and extend.

---

## 9. Git Commit

Suggested commit message:

```text
Added reusable API response validation functions and tests
```

---

## 10. Day 48 Completion Summary

Successfully created three reusable API response validation functions and implemented six positive and negative test scenarios.

All six tests passed successfully. The learning objective for Day 48 was completed.