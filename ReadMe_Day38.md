# Day 38: Mocking POST Requests and Verifying Payloads

## Objective

Learn how to mock POST requests, simulate successful patient creation, and verify that the API client sends the expected JSON request body.

## 1. What is a POST Request?

A POST request is commonly used to create a new resource on the server.

In this exercise, we use patient data as the request payload.

```python
patient_data = {
    "name": "David",
    "dateOfBirth": "1995-05-20",
    "bloodType": "O+",
    "department": "Cardiology"
}
```

## 2. Sending a POST Request

Our custom `APIClient.post()` method accepts the payload through the `data` parameter.

```python
response = patient_api_client.post(
    "/v1/patients",
    data=patient_data
)
```

Inside `APIClient.post()`, the data is passed to the Requests library as JSON:

```python
response = self.session.post(
    url,
    json=data,
    timeout=self.TIMEOUT
)
```

**Important:** The wrapper uses `data` as its parameter name, while the underlying Requests method uses `json` to send the JSON body.

## 3. Mocking the POST Response

We use `Mock()` to create a fake response.

```python
mock_response = Mock()

mock_response.status_code = 201

mock_response.json.return_value = {
    "id": 101,
    "name": "David",
    "status": "Created"
}
```

- `201` represents successful resource creation.
- `json.return_value` defines the response body returned by the mock.

## 4. Replacing the Actual POST Method

We use `monkeypatch` to replace `session.post()` with a mock function.

```python
def mock_post(*args, **kwargs):
    assert kwargs["json"] == patient_data
    return mock_response
```

```python
monkeypatch.setattr(
    patient_api_client.session,
    "post",
    mock_post
)
```

The test does not make a real API request.

## 5. Verifying the Request Payload

This assertion is the main learning point:

```python
assert kwargs["json"] == patient_data
```

It checks whether the API client sends the exact expected dictionary as the JSON request body.

We also tested an incorrect expectation:

```python
assert kwargs["json"]["name"] == "John"
```

The actual request contained `"David"`, so pytest raised an `AssertionError`.

This confirmed that the test detects an incorrect request payload.

## 6. Verifying the Response

```python
assert response.status_code == 201
assert response.json()["name"] == "David"
assert response.json()["status"] == "Created"
```

These assertions verify the mocked response received by the API client.

## 7. Execution

```bash
pytest Patient_API_Framework/tests/test_mock_post.py -v
```

Expected result: **1 passed**

## 8. Key Learnings

- Learned how to mock POST requests.
- Used `Mock()` to simulate a successful creation response.
- Used `monkeypatch` to prevent real API calls.
- Verified the JSON request payload.
- Verified the mocked response status and body.
- Understood the difference between request verification and response verification.
- Observed how an incorrect payload assertion causes a test failure.

## 9. Important Note

This test verifies the request payload passed by the API client and its handling of a mocked response. It does not confirm that the real server created or saved the patient.

## 10. Next Step

Learn to mock PUT and PATCH requests and verify update operations.