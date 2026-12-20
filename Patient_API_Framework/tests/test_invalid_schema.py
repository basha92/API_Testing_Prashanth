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
        validate(
            instance=invalid_response,
            schema=USER_SCHEMA
        )