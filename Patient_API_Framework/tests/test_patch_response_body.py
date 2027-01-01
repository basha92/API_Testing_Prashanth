from unittest.mock import Mock


def test_patient_api_patch_response_body(
    patient_api_client,
    monkeypatch
):
    # Arrange: Create a mock response
    mock_response = Mock()

    mock_response.status_code = 200

    expected_response = {
        "id": 101,
        "name": "David",
        "department": "Neurology"
    }

    mock_response.json.return_value = expected_response

    # Replace the actual PATCH method
    mock_patch = Mock(return_value=mock_response)

    monkeypatch.setattr(
            patient_api_client.session,
            "patch",
            mock_patch
        )

    # Request payload
    patient_data = {
        "department": "Neurology"
    }

    # Act: Send PUT request through APIClient
    response = patient_api_client.patch(
        "/v1/patients/101",
        data=patient_data
    )

    # Assert: Verify status code
    assert response.status_code == 200

    # Assert: Verify complete JSON response
    assert response.json() == expected_response

    # Assert: Verify individual fields
    response_data = response.json()

    assert response_data["id"] == 101
    assert response_data["name"] == "David"
    assert response_data["department"] == "Neurology"