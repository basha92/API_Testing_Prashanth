
import pytest
from unittest.mock import Mock


@pytest.mark.parametrize(
    "status_code, response_body",
    [
        (
            200,
            {
                "message": "Patient deleted successfully",
                "id": 101
            }
        ),
        (
            404,
            {
                "error": "Patient not found"
            }
        ),
        (
            500,
            {
                "error": "Internal server error"
            }
        )
    ]
)
def test_mock_patient_delete_scenarios(
    patient_api_client,
    monkeypatch,
    status_code,
    response_body
):

    mock_response = Mock()
    mock_response.status_code = status_code
    mock_response.json.return_value = response_body

    def mock_delete(*args, **kwargs):
        return mock_response

    monkeypatch.setattr(
        patient_api_client.session,
        "delete",
        mock_delete
    )

    response = patient_api_client.delete(
        "/v1/patients/101"
    )

    assert response.status_code == status_code
    assert response.json() == response_body
