
import requests


def test_basic_auth_success():
    response = requests.get(
        "https://httpbin.org/basic-auth/testuser/testpass",
        auth=("testuser", "testpass"),
        timeout=10
    )

    assert response.status_code == 200
    assert response.json()["authenticated"] is True
    assert response.json()["user"] == "testuser"
    print(response.status_code)


def test_basic_auth_invalid_password():
    response = requests.get(
        "https://httpbin.org/basic-auth/testuser/testpass",
        auth=("testuser", "wrongpass"),
        timeout=10
    )

    assert response.status_code == 401
    print(response.status_code)
