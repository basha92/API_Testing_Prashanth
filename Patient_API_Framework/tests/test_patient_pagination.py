#this is testing the first page to higher limit
'''
def test_get_patients_first_page(patient_api_client):

    #params = {
    #    "page": 1,
    #    "limit": 10
    #}

    #larger limit
    params = {
        "page": 1,
        "limit": 1000
    }

    #response_1 = patient_api_client.get(
    #    "/v1/patients",
    #    params={"page": 1, "limit": 10}
    #)

    #response_2 = patient_api_client.get(
    #        "/v1/patients",
    #        params={"page": 2, "limit": 10}
    #    )

    response_1 = patient_api_client.get(
        "/v1/patients",
        params=params
    )

    assert response_1.status_code == 200
    #assert response_2.status_code == 200

    response_data_1 = response_1.json() ["data"]
    #response_data_2 = response_2.json() ["data"]

    #assert response_data_1 != response_data_2

    assert "data" in response_data_1
    assert isinstance(response_data_1["data"], list)
    assert len(response_data_1["data"]) <= 10
'''

'''
def test_get_page_zero(patient_api_client):

    params = {
        "page": 0,
        "limit": 10
    }


    response = patient_api_client.get(
        "/v1/patients",
        params=params
    )

    print(response.status_code)
    assert response.status_code == 200
'''

'''def test_get_page_negative(patient_api_client):

    params = {
        "page": -1,
        "limit": 10
    }


    response = patient_api_client.get(
        "/v1/patients",
        params=params
    )

    print(response.status_code)
    #assert response.status_code == 200'''

def test_zero_limit(patient_api_client):

    params = {
        "page": 1,
        "limit": 0
    }


    response = patient_api_client.get(
        "/v1/patients",
        params=params
    )

    print(response.status_code)
    #assert response.status_code == 200