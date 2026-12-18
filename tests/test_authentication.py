
import requests
from utils.api_client import APIClient


#Test 1: Valid credentials
def test_basic_auth_success(basic_auth_client):

    response = basic_auth_client.get(
        "/basic-auth/testuser/testpass"
    )

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["authenticated"] is True
    assert response_data["user"] == "testuser"

    print(response.status_code)
    print(response_data)


def test_basic_auth_invalid_password():

    client = APIClient(
        base_url="https://httpbin.org",
        auth=("testuser", "wrongpass")
    )

    try:
        response = client.get(
            "/basic-auth/testuser/testpass"
        )

        assert response.status_code == 401

    finally:
        client.session.close()

    print(response.status_code)
