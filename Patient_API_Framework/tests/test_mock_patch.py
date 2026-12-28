from unittest.mock import Mock


def test_mock_patient_patch(patient_api_client, monkeypatch):

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "id": 101,
        "name": "David",
        "department": "Neurology",
        "status": "Updated"
    }

    # Send only the field that needs updating
    patient_data = {
        "department": "Neurology"
    }

    def mock_patch(*args, **kwargs):
        assert kwargs["json"] == patient_data
        return mock_response

    monkeypatch.setattr(
        patient_api_client.session,
        "patch",
        mock_patch
    )

    response = patient_api_client.patch(
        "/v1/patients/101",
        data=patient_data
    )

    assert response.status_code == 200
    assert response.json()["department"] == "Neurology"
    assert response.json()["status"] == "Updated"