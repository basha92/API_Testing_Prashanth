from jsonschema import validate, FormatChecker
from schemas.patient_schema import PATIENTS_RESPONSE_SCHEMA


def test_patient_response_schema(patient_api_client):
    response = patient_api_client.get(
        "/v1/patients?page=1&limit=10",
    )

    assert response.status_code == 200

    response_data = response.json()

    validate(
        instance=response_data,
        schema=PATIENTS_RESPONSE_SCHEMA,
        format_checker=FormatChecker()
    )