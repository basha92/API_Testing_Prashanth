def validate_required_fields(response_data, required_fields):
    missing_fields = [
        field
        for field in required_fields
        if field not in response_data
    ]

    assert not missing_fields, (
        f"Missing required fields: {missing_fields}"
    )


def validate_field_values(response_data, expected_values):
    for field, expected_value in expected_values.items():
        assert response_data.get(field) == expected_value, (
            f"Incorrect value for '{field}'. "
            f"Expected: {expected_value}, "
            f"Actual: {response_data.get(field)}"
        )

def validate_no_unexpected_fields(response_data, allowed_fields):

    unexpected_fields = [
        field
        for field in response_data
        if field not in allowed_fields
    ]

    assert not unexpected_fields, (
        f"Unexpected fields found: {unexpected_fields}"
    )