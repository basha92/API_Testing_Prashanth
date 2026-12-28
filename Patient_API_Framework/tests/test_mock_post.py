from unittest.mock import Mock
import json

def test_mock_patient_creation(patient_api_client, monkeypatch):

    mock_response = Mock()

    mock_response.status_code = 201

    mock_response.json.return_value = {
        "id": 101,
        "name": "John",
        "status": "Created"
    }

    def mock_post(*args, **kwargs):
        #assert kwargs["json"] == patient_data
        assert kwargs["json"]["name"] == "John"
        return mock_response

    monkeypatch.setattr(
        patient_api_client.session,
        "post",
        mock_post
    )

    patient_data = {
        "name": "John",
        "dateOfBirth": "1995-05-20",
        "bloodType": "O+",
        "department": "Cardiology"
    }

    response = patient_api_client.post(
        "/v1/patients",
        data=patient_data
    )

    assert response.status_code == 201
    assert response.json()["name"] == "John"
    assert response.json()["status"] == "Created"