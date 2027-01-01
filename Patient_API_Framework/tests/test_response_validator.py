from utils.response_validator import *
import pytest


def test_required_fields_present():

    response_data = {
        "id": 101,
        "name": "David",
        "department": "Neurology"
    }

    required_fields = ["id", "name", "department"]

    validate_required_fields(response_data, required_fields)


def test_required_field_missing():

    response_data = {
        "id": 101,
        "name": "David"
    }

    required_fields = ["id", "name", "department"]

    with pytest.raises(
        AssertionError,
        match="Missing required fields: \\['department'\\]"
    ):
        validate_required_fields(response_data, required_fields)

def test_expected_field_values():

    response_data = {
        "id": 101,
        "name": "David",
        "department": "Neurology"
    }

    expected_values = {
        "name": "David",
        "department": "Neurology"
    }

    validate_field_values(response_data, expected_values)


def test_incorrect_field_values():

    response_data = {
        "id": 101,
        "name": "David",
        "department": "Cardiology"
    }

    expected_values = {
        "name": "David",
        "department": "Neurology"
    }

    with pytest.raises(AssertionError, match="Incorrect value for 'department'"):
        validate_field_values(response_data, expected_values)

def test_no_unexpected_fields():

    response_data = {
        "id": 101,
        "name": "David",
        "department": "Neurology"
    }

    allowed_fields = ["id", "name", "department"]

    validate_no_unexpected_fields(response_data, allowed_fields)


def test_unexpected_field_present():

    response_data = {
        "id": 101,
        "name": "David",
        "department": "Neurology",
        "age": 31
    }

    allowed_fields = ["id", "name", "department"]

    with pytest.raises(
        AssertionError,
        match="Unexpected fields found: \\['age'\\]"
    ):
        validate_no_unexpected_fields(response_data, allowed_fields)