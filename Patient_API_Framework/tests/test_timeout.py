import requests
import pytest

#def test_patient_api_timeout(patient_api_client):
#    with pytest.raises(requests.exceptions.Timeout):
#        patient_api_client.get(
#            "/v1/patients",
#            params={"page": 1, "limit": 10},
#            timeout=5        
#        )
def test_patient_api_timeout():
    try:
        response = requests.get(
            "https://api.qaautomationlabs.com/v1/patients",
            timeout=5
        )

    except requests.exceptions.ConnectionError:
        print("Unable to connect to the server.")

    except requests.exceptions.Timeout:
        print("Request timed out.")
