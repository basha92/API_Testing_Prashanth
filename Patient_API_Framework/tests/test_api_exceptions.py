import pytest
import requests
from unittest.mock import Mock


def test_patient_api_connection_error(
    patient_api_client,
    monkeypatch
):

    def mock_get(*args, **kwargs):
        raise requests.exceptions.ConnectionError(
            "Unable to connect to server"
        )

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    with pytest.raises(requests.exceptions.ConnectionError):
        patient_api_client.get(
            "/v1/patients",
            params={"page": 1, "limit": 10}
        )


def test_patient_api_timeout(
    patient_api_client,
    monkeypatch
):

    def mock_get(*args, **kwargs):
        raise requests.exceptions.Timeout(
            "Request timed out"
        )

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    with pytest.raises(requests.exceptions.Timeout):
        patient_api_client.get(
            "/v1/patients",
            params={"page": 1, "limit": 10}
        )


def test_patient_api_invalid_json(
    patient_api_client,
    monkeypatch
):

    mock_response = Mock()
    mock_response.status_code = 500
    mock_response.json.side_effect = requests.exceptions.JSONDecodeError(
        "Invalid JSON",
        "<html>Server Error</html>",
        0
    )

    def mock_get(*args, **kwargs):
        return mock_response

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    response = patient_api_client.get("/v1/patients")

    assert response.status_code == 500

    with pytest.raises(requests.exceptions.JSONDecodeError):
        response.json()