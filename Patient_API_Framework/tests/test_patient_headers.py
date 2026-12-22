import json

def test_patient_response_headers(patient_api_client):
    response = patient_api_client.get(
        "/v1/patients",
        params={"page": 1, "limit": 10}
    )

    assert response.status_code == 200
    assert "application/json" in response.headers.get(
        "Content-Type", ""
    )

    print("Status:", response.status_code)
    print("Headers:", json.dumps(dict(response.headers), indent=4))
    print("Content-Type:", response.headers.get("Content-Type"))