from unittest.mock import Mock


def test_patient_api_put_request_details(
    patient_api_client,
    monkeypatch
):
    # 1. Create a fake API response
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "id": 101,
        "name": "David",
        "department": "Neurology"
    }

    # 2. Create a mock PUT method
    mock_put = Mock(return_value=mock_response)

    # 3. Replace the real PUT method
    monkeypatch.setattr(
        patient_api_client.session,
        "put",
        mock_put
    )

    # 4. Prepare the full patient data
    patient_data = {
        "name": "David",
        "dateOfBirth": "1995-05-20",
        "bloodType": "O+",
        "department": "Neurology"
    }

    # 5. Prepare request headers
    request_headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer test-token"
    }

    # 6. Send the PUT request through APIClient
    response = patient_api_client.put(
        "/v1/patients/101",
        data=patient_data,
        headers=request_headers
    )

    # 7. Verify the response
    assert response.status_code == 200

    # 8. Verify the request details
    mock_put.assert_called_once_with(
        "https://api.qaautomationlabs.com/v1/patients/101",
        json=patient_data,
        headers=request_headers,
        timeout=patient_api_client.TIMEOUT
    )