# Days 35–36: Mocking API Requests and Responses

## Objective

Learn how to simulate API errors and responses without sending real HTTP requests.

## Day 35: Mocking Timeout Exceptions

### Concepts Learned

- `monkeypatch` replaces an existing method or attribute during a test.
- A mocked method can simulate an exception without making a real network request.
- `pytest.raises()` verifies that the expected exception occurs.
- Pytest restores the original method after the test finishes.

### Example

```python
def test_patient_api_timeout(patient_api_client, monkeypatch):

    def mock_get(*args, **kwargs):
        raise requests.exceptions.Timeout("Request timed out")

    monkeypatch.setattr(
        patient_api_client.session,
        "get",
        mock_get
    )

    with pytest.raises(requests.exceptions.Timeout):
        patient_api_client.get(
            "/v1/patients",
            params={"page": 1, "limit": 10}
        )
```

### Key Takeaways

- Mocking avoids dependence on network availability.
- `monkeypatch.setattr()` replaces the real GET method.
- `pytest.raises()` checks whether the expected exception was raised.

---

## Day 36: Mocking API Responses

### Concepts Learned

Used `unittest.mock.Mock` to create a fake API response.

Important elements:

| Code | Purpose |
|---|---|
| `Mock()` | Creates a fake object. |
| `status_code` | Sets the simulated HTTP status code. |
| `json.return_value` | Defines the JSON returned by `response.json()`. |
| `monkeypatch.setattr()` | Replaces the real GET method. |

### Example

```python
mock_response = Mock()

mock_response.status_code = 400

mock_response.json.return_value = {
    "error": "Invalid request"
}

def mock_get(*args, **kwargs):
    return mock_response
```

The mocked response is returned instead of making a real API request.

### Assertions

```python
assert response.status_code == 400
assert response.json() == {
    "error": "Invalid request"
}
```

### Key Takeaways

- Mock responses can simulate different HTTP status codes.
- JSON response bodies can be controlled during testing.
- Mocking helps test client-side handling without depending on the actual API.

---

## Day 35–36 Summary

Learned two mocking techniques:

1. Mocking exceptions to test timeout handling.
2. Mocking response objects to simulate API responses.

These techniques make tests more controlled and reduce dependence on external services.