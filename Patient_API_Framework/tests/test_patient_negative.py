import pytest

@pytest.mark.parametrize("page_value", ["abc", "1.5", "-5", "9999"])
def test_invalid_page(patient_api_client, page_value):

    params = {
        "page": page_value,
        "limit": 10
    }


    response = patient_api_client.get(
        "/v1/patients",
        params=params
    )

    print(f"Input page: {page_value}")
    print(f"Status code: {response.status_code}")
    print(f"Response: {response.text}")


def test_invalid_parameters(patient_api_client):

    params = {
        "page": [],
        "limit": []
    }

    response = patient_api_client.get(
        "/v1/patients",
        params=params
    )

    print(f"Status code: {response.status_code}")
    print(f"Response: {response.text}")

@pytest.mark.parametrize("limit_value", ["abc", "1.5", "-5", "9999"])
def test_invalid_limit(patient_api_client, limit_value):

    params = {
        "page": 1,
        "limit": limit_value
    }


    response = patient_api_client.get(
        "/v1/patients",
        params=params
    )

    print(f"Input page: {limit_value}")
    print(f"Status code: {response.status_code}")
    print(f"Response: {response.text}")