#Code	                Meaning
#Mock()	                Creates a fake object.
#status_code = 200	    Sets the simulated HTTP status.
#json.return_value	    Defines the fake JSON response.
#return mock_response	Returns the fake response instead of making a real request.
#monkeypatch.setattr()	Replaces the real GET method.

import pytest
import requests
from unittest.mock import Mock


def test_patient_api_success(patient_api_client, monkeypatch):

    mock_response = Mock()
    mock_response.status_code = 400
    mock_response.json.return_value = {
        #"data": [
        #    {
        #        "id": 1,
        #        "name": "John",
        #        "status": "Active"
        #    }
        #]

        "data": [ ]
    }

    def mock_get(*args, **kwargs):
        return mock_response

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    response = patient_api_client.get("/v1/patients")

    assert response.status_code == 400
    assert "data" in response.json()
    assert len(response.json()["data"]) == 0