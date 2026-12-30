from unittest.mock import Mock


def test_patient_api_post_request_details(
    patient_api_client,
    monkeypatch
):

    mock_response = Mock()
    mock_response.status_code = 201
    mock_response.json.return_value = {
        "id": 101,
        "name": "David",
        "status": "Created"
    }

    mock_post = Mock(return_value=mock_response)

    monkeypatch.setattr(
        patient_api_client.session,
        "post",
        mock_post
    )

    patient_data = {
        "name": "David",
        "dateOfBirth": "1995-05-20",
        "bloodType": "O+",
        "department": "Cardiology"
    }

    request_headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer test-token"
    }

    patient_api_client.post(
        "/v1/patients",
        data=patient_data,
        headers=request_headers
    )

    mock_post.assert_called_once_with(
        "https://api.qaautomationlabs.com/v1/patients",
        json=patient_data,
        headers=request_headers,
        timeout=patient_api_client.TIMEOUT
    )