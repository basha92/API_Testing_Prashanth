from unittest.mock import Mock
import pytest


def test_patient_response_missing_department(
    patient_api_client,
    monkeypatch
):
    # Arrange: Create a mock response
    mock_response = Mock()

    mock_response.status_code = 200

    mock_response.json.return_value = {
        "id": 101,
        "name": "David"
    }

    # Replace the actual GET method
    mock_get = Mock(return_value=mock_response)

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

     # Act: Send GET request
    response = patient_api_client.get("/v1/patients/101")

    # Assert: Verify status code
    assert response.status_code == 200

    # Assert: Verify required fields
    response_data = response.json()

    assert "id" in response_data
    assert "name" in response_data
    #assert "department" in response_data   #returns assertion error because there is no dept.

    #proper negative tests that pass when they detect invalid response data.
    with pytest.raises(AssertionError):
        assert "department" in response_data