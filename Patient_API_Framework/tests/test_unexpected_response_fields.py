from unittest.mock import Mock
import pytest

def test_patient_response_unexpected_field(
    patient_api_client,
    monkeypatch
):
    # Arrange: Create a mock response
    mock_response = Mock()

    mock_response.status_code = 200

    mock_response.json.return_value = {
        "id": 101,
        "name": "David",
        "department": "Cardiology",
        "age": 31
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


    expected_response = {
        "id": 101,
        "name": "David",
        "department": "Cardiology",
    }

    with pytest.raises(AssertionError):
        assert response.json() == expected_response  #This checks both the keys and values.