# Day 33: API Response Headers Testing

## Objective
Inspect and validate response headers returned by an API using Python Requests and pytest.

## API
- Base URL: `https://api.qaautomationlabs.com`
- Endpoint: `GET /v1/patients`
- Query parameters: `page=1`, `limit=10`

## Concepts
- HTTP response headers
- `response.headers`
- Safe header access with `.get()`
- Content-Type validation
- Inspecting headers for an endpoint that does not exist
- Separating observed behaviour from contract requirements

## Common headers
| Header | Purpose |
|---|---|
| `Content-Type` | Describes the response body format |
| `Content-Length` | Gives the response body size in bytes |
| `Cache-Control` | Gives caching instructions |
| `Date` | Shows the response date and time |

## Inspect response headers
```python
def test_patient_response_headers(patient_api_client):
    response = patient_api_client.get(
        "/v1/patients",
        params={"page": 1, "limit": 10}
    )

    print("Status:", response.status_code)
    print("Headers:", response.headers)
    print("Content-Type:", response.headers.get("Content-Type"))
```

Run:
```bash
pytest tests/test_patient_headers.py -v -s
```

## Check JSON content type
```python
def test_patient_content_type(patient_api_client):
    response = patient_api_client.get(
        "/v1/patients",
        params={"page": 1, "limit": 10}
    )

    assert response.status_code == 200
    assert "application/json" in response.headers.get("Content-Type", "")
```

The empty-string default prevents a missing header from causing a `KeyError`. Confirm the expected content type with the API contract before using it as a formal assertion.

## Observed response
The successful patient response showed:
- HTTP status: `200`
- `Content-Type`: `application/json; charset=utf-8`
- `Content-Length`: `824`
- `X-Total-Count`: `35`
- `X-Request-Id`: present
- `Content-Encoding`: `gzip`

Request IDs, response time and content length may change between requests. Avoid hard-coding dynamic values.

## Exercise
1. Check whether the response contains `Content-Type`.
2. Check whether the content type indicates JSON.
3. Print all response headers and identify three.
4. Request an endpoint that does not exist. Inspect its status, body and headers without assuming the result.

## Takeaway
Validate headers that matter to the API contract. Use safe access when a header may be absent.
