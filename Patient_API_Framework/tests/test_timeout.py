import requests
import pytest

#def test_patient_api_timeout(patient_api_client):
#    with pytest.raises(requests.exceptions.Timeout):
#        patient_api_client.get(
#            "/v1/patients",
#            params={"page": 1, "limit": 10},
#            timeout=5        
#        )

#def test_patient_api_timeout():
#    try:
#        response = requests.get(
#            "https://api.qaautomationlabs.com/v1/patients",
#            timeout=5
#        )
#
#    except requests.exceptions.ConnectionError:
#        print("Unable to connect to the server.")
#
#    except requests.exceptions.Timeout:
#        print("Request timed out.")

#day 35 monkey patch for timeout

#Code	                                Purpose
#mock_get()	                            Creates a fake GET request function.
#raise requests.exceptions.Timeout()	Simulates a timeout.
#monkeypatch.setattr()	                Replaces the real GET method temporarily.
#pytest.raises()	                    Checks whether the expected exception occurs.
#patient_api_client.get()	            Calls your actual API client method.

#Important: Your APIClient.get() method calls self.session.get(). We replace that exact method, so the test does not send a real request.

def test_patient_api_timeout(patient_api_client, monkeypatch):

    def mock_get(*args, **kwargs):
        raise requests.exceptions.Timeout("Request timed out")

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