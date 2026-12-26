#Code	                Meaning
#Mock()	                Creates a fake object.
#status_code = 200	    Sets the simulated HTTP status.
#json.return_value	    Defines the fake JSON response.
#return mock_response	Returns the fake response instead of making a real request.
#monkeypatch.setattr()	Replaces the real GET method.

import pytest
import requests
from unittest.mock import Mock


@pytest.mark.parametrize(
    "status_code, response_body",
    [
        (
            200,
            {
                "data": [
                    {
                        "id": 1,
                        "name": "John",
                        "status": "Active"
                    }
                ]
            }
        ),
        (
            400,
            {"error": "Invalid request"}
        ),
        (
            404,
            {"error": "Patient not found"}
        ),
        (
            500,
            {"error": "Internal server error"}
        )
    ]
)
def test_patient_api_mock_response(
    patient_api_client,
    monkeypatch,
    status_code,
    response_body
):

    mock_response = Mock()
    mock_response.status_code = status_code
    mock_response.json.return_value = response_body
    #{
        #"data": [
        #    {
        #        "id": 1,
        #        "name": "John",
        #        "status": "Active"
        #    }
        #]

        #"data": [ ]
    #}

    def mock_get(*args, **kwargs):
        return mock_response

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    response = patient_api_client.get("/v1/patients")

    #assert response.status_code == 400
    #assert "data" in response.json()
    #assert len(response.json()["data"]) == 0

    assert response.status_code == status_code
    assert response.json() == response_body