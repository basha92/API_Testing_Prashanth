#libraries
from jsonschema import validate
from schemas.user_schema import USER_SCHEMA

def test_user_response_schema(api_client):
    response = api_client.get("/users/1")

    assert response.status_code == 200

    response_data = response.json()

    validate(
        instance=response_data,
        schema=USER_SCHEMA
    )