from unittest.mock import Mock

#Step 1: Create a mock response
def test_mock_patient_put(patient_api_client, monkeypatch):

    mock_response = Mock()

    mock_response.status_code = 200

    mock_response.json.return_value = {
        "id": 101,
        "name": "David",
        "department": "Neurology",
        "status": "Updated"
    }


    #Step 2: Create the PUT payload
    patient_data = {
    "name": "David",
    "dateOfBirth": "1995-05-20",
    "bloodType": "O+",
    "department": "Neurology"
    }

    
    #Step 3: Mock the PUT method
    def mock_put(*args, **kwargs):
        assert kwargs["json"] == patient_data
        return mock_response

    
    #Replace the actual method:
    monkeypatch.setattr(
    patient_api_client.session,
    "put",
    mock_put
    )

    
    #Step 4: Send the PUT request
    response = patient_api_client.put(
    "/v1/patients/101",
    data=patient_data
    )

    
    #Step 5: Verify the response
    assert response.status_code == 200
    assert response.json()["name"] == "David"
    assert response.json()["department"] == "Neurology"
    assert response.json()["status"] == "Updated"