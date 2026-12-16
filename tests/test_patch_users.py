#this is part of day 26  - api testing
import json

def test_patch_user_email(api_client):
    update_data = {
        "email": "arun.updated@example.com"
    }

    response = api_client.patch(
        "users/1",
        update_data
    )

    assert response.status_code == 200

    response_data = response.json()
    print(json.dumps(response_data, indent=4))                     #print(json.dumps(put_data, indent=4)) - for ref.

    assert response_data["id"] == 1
    assert response_data["email"] == "arun.updated@example.com"


def test_patch_user_name(api_client):
    update_data = {
        "username": "QA Tester"
    }

    response = api_client.patch(
        "users/2",
        update_data
    )

    assert response.status_code == 200

    response_data = response.json()
    print(json.dumps(response_data, indent=4))                     #print(json.dumps(put_data, indent=4)) - for ref.

    assert response_data["id"] == 2
    assert response_data["username"] == "QA Tester"

#negatice scenario - empty patch
def test_patch_user_with_empty_data(api_client):
    response = api_client.patch(
        "users/1",
        {}
    )

    response_data = response.json()
    
    print(response.status_code)
    print(json.dumps(response_data, indent=4))
    