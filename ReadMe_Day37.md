# Day 37: Parameterized Mock Response Testing

## Objective
Learn how to use `pytest.mark.parametrize` to test multiple API response scenarios with a single test function.

## 1. What is Parameterization?

Parameterization allows us to run the same test function multiple times with different input values.

Instead of writing separate tests for HTTP 200, 400, 404, and 500 responses, we can define all scenarios in one test.

## 2. Key Concepts

### `pytest.mark.parametrize`

Used to provide multiple sets of input values to a test function.

```python
@pytest.mark.parametrize(
    "status_code, response_body",
    [
        (200, {"data": [{"id": 1, "name": "John"}]}),
        (400, {"error": "Invalid request"}),
        (404, {"error": "Patient not found"}),
        (500, {"error": "Internal server error"})
    ]
)
```

Each pair of values runs as a separate test case.

### Mock response

We use `unittest.mock.Mock` to create a fake API response.

```python
mock_response = Mock()
mock_response.status_code = status_code
mock_response.json.return_value = response_body
```

- `status_code` represents the HTTP status code.
- `json.return_value` defines the JSON body returned when `.json()` is called.

### Monkeypatch

We replace the actual `session.get()` method with our mock function.

```python
monkeypatch.setattr(
    patient_api_client.session,
    "get",
    mock_get
)
```

This prevents the test from making a real API request.

## 3. Test Implementation

File: `Patient_API_Framework/tests/test_mock_response.py`

The test covers four scenarios:

| Scenario | Status Code | Response |
|---|---:|---|
| Successful request | 200 | Patient data |
| Bad request | 400 | Invalid request |
| Not found | 404 | Patient not found |
| Server error | 500 | Internal server error |

```python
response = patient_api_client.get("/v1/patients")

assert response.status_code == status_code
assert response.json() == response_body
```

## 4. Execution

```bash
pytest Patient_API_Framework/tests/test_mock_response.py -v
```

Expected result: **4 passed**

## 5. Key Learnings

- Learned to parameterize tests using `pytest.mark.parametrize`.
- Tested multiple HTTP status codes using one test function.
- Used `Mock()` to simulate API responses.
- Used `monkeypatch` to replace the actual API method.
- Understood that mocked responses verify client-side handling, not actual server behavior.

## 6. Important Note

These tests do not confirm that the real API server returns the configured status codes. They verify that the API client handles the mocked responses as expected.

## 7. Next Step

Learn to mock POST requests and verify request payloads.