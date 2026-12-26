# Day 37: Parameterized Mock API Testing

## Objective

Use `pytest.mark.parametrize` to execute the same mock response test with multiple status codes and response bodies.

## Concepts Learned

### 1. Parameterization

`pytest.mark.parametrize` allows one test function to run multiple times with different input values.

### 2. Mock response

Used `Mock()` to create a fake API response.

The test sets:

- HTTP status code
- JSON response body

### 3. Parameterized scenarios

The test covers four simulated API responses:

| Scenario | Status Code | Response Body |
|---|---:|---|
| Successful response | 200 | Patient data |
| Invalid request | 400 | Invalid request error |
| Patient not found | 404 | Patient not found error |
| Server error | 500 | Internal server error |

### Example

```python
@pytest.mark.parametrize(
    "status_code, response_body",
    [
        (
            200,
            {
                "data": [
                    {
                        "id": 1,
                        "name": "John",
                        "status": "Active"
                    }
                ]
            }
        ),
        (400, {"error": "Invalid request"}),
        (404, {"error": "Patient not found"}),
        (500, {"error": "Internal server error"})
    ]
)
def test_patient_api_mock_response(
    patient_api_client,
    monkeypatch,
    status_code,
    response_body
):

    mock_response = Mock()
    mock_response.status_code = status_code
    mock_response.json.return_value = response_body

    def mock_get(*args, **kwargs):
        return mock_response

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    response = patient_api_client.get("/v1/patients")

    assert response.status_code == status_code
    assert response.json() == response_body
```

## Test Execution

Run the test:

```bash
pytest Patient_API_Framework/tests/test_mock_response.py -v
```

Expected result: Four test cases should execute, one for each parameter set.

## Key Takeaways

- Parameterization avoids writing separate test functions for similar scenarios.
- Each parameter set creates a separate test execution.
- Mocking allows different response codes and JSON bodies to be tested without network requests.
- Assertions verify that the API client returns the configured mocked response.

## Important Note

These are mocked response tests. They verify how the client handles the simulated responses. They do not verify that the actual API server produces those responses.

## Day 37 Summary

Learned how to combine `pytest.mark.parametrize` and `Mock()` to test multiple API response scenarios using one reusable test function.