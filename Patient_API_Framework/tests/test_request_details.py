from unittest.mock import Mock


def test_patient_api_get_request_details(
    patient_api_client,
    monkeypatch
):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "data": []
    }

    def mock_get(*args, **kwargs):
        mock_get.call_args = (args, kwargs)
        return mock_response

    mock_get = Mock(return_value=mock_response)

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    patient_api_client.get(
        "/v1/patients",
        params={"page": 1, "limit": 10}
    )

    #asserting the outputs
    #args, kwargs = mock_get.call_args

    #assert args[0] == "https://api.qaautomationlabs.com/v1/patients"
    #assert kwargs["params"] == {"page": 1, "limit": 10}
    #assert kwargs["timeout"] == patient_api_client.TIMEOUT

    #using called once:
    mock_get.assert_called_once_with(
        "https://api.qaautomationlabs.com/v1/patients",
        params={"page": 1, "limit": 10},
        headers=None,
        timeout=patient_api_client.TIMEOUT
    )

