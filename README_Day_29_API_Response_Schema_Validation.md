# Day 29: API Response Schema Validation

## Goal

Learn how to validate an API response against a JSON Schema. Schema validation checks whether the response has the expected structure, required fields, and data types.

## What I learned

- A JSON Schema describes the expected structure of JSON data.
- `type` checks the data type of a field.
- `properties` defines fields and their validation rules.
- `required` checks that specified fields are present.
- `jsonschema.validate()` validates a response against a schema.
- `ValidationError` is raised when the response does not match the schema.

## 1. Install the dependency

Install the `jsonschema` package:

```powershell
pip install jsonschema
```

Add it to the root `requirements.txt` so local environments and GitHub Actions install it:

```text
pytest
requests
pytest-html
jsonschema
```

## 2. Create the user schema

File: `Patient_API_Framework/schemas/user_schema.py`

```python
USER_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "username": {"type": "string"},
        "email": {"type": "string"}
    },
    "required": ["id", "name", "username", "email"]
}
```

The schema expects a JSON object with four required fields. Each field must have the specified data type.

## 3. Positive schema validation test

File: `Patient_API_Framework/tests/test_user_schema.py`

```python
from jsonschema import validate
from schemas.user_schema import USER_SCHEMA


def test_user_response_schema(api_client):
    response = api_client.get("/users/1")

    assert response.status_code == 200

    response_data = response.json()
    validate(instance=response_data, schema=USER_SCHEMA)
```

This test:
1. Sends a GET request for user 1.
2. Checks that the API returns HTTP 200.
3. Converts the response body to JSON.
4. Validates the JSON response against `USER_SCHEMA`.

If the response does not match the schema, `validate()` raises a `ValidationError` and the test fails.

## 4. Negative schema validation test

File: `Patient_API_Framework/tests/test_invalid_schema.py`

```python
import pytest
from jsonschema import validate, ValidationError
from schemas.user_schema import USER_SCHEMA


def test_invalid_user_schema():
    invalid_response = {
        "id": "1",
        "name": "John",
        "username": "john123",
        "email": "john@example.com"
    }

    with pytest.raises(ValidationError):
        validate(instance=invalid_response, schema=USER_SCHEMA)
```

This test uses a string for `id`, while the schema requires an integer. The test passes when `validate()` raises `ValidationError`.

## 5. Required fields versus data types

These rules check different things:

- `required` checks whether a field exists.
- `type` checks whether the field has the correct data type.

A response can contain all four fields but still fail validation if `id` is a string instead of an integer. It can also fail if a required field such as `email` is missing.

## 6. Run the tests

From the project root, activate your virtual environment if needed, then run:

```powershell
pytest -v
```

To run only the schema tests:

```powershell
pytest -v tests/test_user_schema.py tests/test_invalid_schema.py
```

## 7. Day 29 GitHub review

Commit reviewed:

- Commit: `3b9530706e2703717d0feb6bc14d0f77170a2961`
- Commit message: `validation schema`

### Review summary

The schema and the positive and negative test logic were structured correctly.

### CI issue found

The GitHub Actions run failed during test collection because `jsonschema` was not installed in the CI environment:

```text
ModuleNotFoundError: No module named 'jsonschema'
```

The root `requirements.txt` did not include `jsonschema`. The tests did not execute in that run, so the failure did not establish whether the test logic passed or failed.

GitHub Actions run:
https://github.com/basha92/API_Testing_Prashanth/actions/runs/50628865119

### Required follow-up

1. Add `jsonschema` to the root `requirements.txt`.
2. Install dependencies locally with `pip install -r requirements.txt`.
3. Run the test suite.
4. Commit and push the dependency update.
5. Check that GitHub Actions completes successfully.

## 8. Key takeaways

- API status-code checks alone do not confirm that the response body has the expected structure.
- JSON Schema helps validate response fields, required properties, and data types.
- Positive tests check valid responses.
- Negative tests confirm that invalid responses are rejected.
- Dependencies used by tests must be listed in `requirements.txt` so CI can install them.

## Next step

Day 30 builds on this lesson by covering nested objects, arrays, allowed values with `enum`, numeric limits, and unexpected properties.
