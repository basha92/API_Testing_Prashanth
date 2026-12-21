import json

def test_basic_auth_success(api_client):

    #using dummy header
    #headers = {
    #"Authorization": "Bearer your_access_token"
    #}

    #using dummy api key:
    #this needs to be used with the url: "https://jsonplaceholder.typicode.com"
    headers = {
    "X-API-Key": "dummy_api_key"
    }

    response_get = api_client.get(
        "users/1",
        headers=headers
    )

    #response_get = api_client.get(
       # "https://httpbin.org/basic-auth/testuser/testpass"
    #)
    get_data = response_get.json()
    print(json.dumps(get_data, indent=4))
    assert response_get.status_code == 200
    assert len(response_get.json()) > 0
    #assert response_get.json()["authenticated"] is True
    #assert response_get.json()["user"] == "testuser"
