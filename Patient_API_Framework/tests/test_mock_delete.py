from unittest.mock import Mock


def test_mock_patient_delete(patient_api_client, monkeypatch):

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "message": "Patient deleted successfully",
        "id": 101
    }

    def mock_delete(*args, **kwargs):
        return mock_response

    monkeypatch.setattr(
        patient_api_client.session,
        "delete",
        mock_delete
    )

    response = patient_api_client.delete(
        "/v1/patients/101"
    )

    assert response.status_code == 200
    assert response.json()["id"] == 101
    assert response.json()["message"] == "Patient deleted successfully"