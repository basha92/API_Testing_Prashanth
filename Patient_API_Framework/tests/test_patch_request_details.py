from unittest.mock import Mock


def test_patient_api_patch_request_details(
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

    # 2. Create a mock PATCH method
    mock_patch = Mock(return_value=mock_response)

    # 3. Replace the real PATCH method
    monkeypatch.setattr(
        patient_api_client.session,
        "patch",
        mock_patch
    )

    # 4. Prepare partial patient data
    patient_data = {
        "department": "Opthamology"
    }

    # 5. Prepare request headers
    request_headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer test-token"
    }

    # 6. Send the PATCH request
    response = patient_api_client.patch(
        "/v1/patients/101",
        data=patient_data,
        headers=request_headers
    )

    # 7. Verify the response
    assert response.status_code == 200

    # 8. Verify the request details
    mock_patch.assert_called_once_with(
        "https://api.qaautomationlabs.com/v1/patients/101",
        json=patient_data,
        headers=request_headers,
        timeout=patient_api_client.TIMEOUT
    )