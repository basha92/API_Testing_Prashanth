# Day 32: API Negative Testing

## Objective
Test how an API handles invalid, missing or unexpected input.

## API
- Base URL: `https://api.qaautomationlabs.com`
- Endpoint: `GET /v1/patients`
- Query parameters: `page` and `limit`

## Concepts
- Invalid parameter values
- Missing parameters
- Incorrect data types
- Boundary and unusual values
- pytest parameterization
- Inspecting status, body and metadata
- Comparing actual behaviour with the API specification

## Example parameterized test
```python
import pytest

@pytest.mark.parametrize("page_value", ["abc", "hello", "1.5", "-5"])
def test_invalid_page_values(patient_api_client, page_value):
    response = patient_api_client.get(
        "/v1/patients",
        params={"page": page_value, "limit": 10}
    )

    print(f"Input page: {page_value}")
    print(f"Status code: {response.status_code}")
    print(f"Response: {response.text}")
```

## Suggested test inputs
- Invalid page text, such as `abc`
- Decimal page value, such as `1.5`
- Invalid limit text, such as `xyz`
- Decimal limit value
- Very large page value
- Missing page or limit parameter

## What to inspect
1. Input values sent
2. HTTP status code
3. Response body
4. Number of returned records
5. Pagination metadata, if present

## QA notes
- Do not assume every API returns HTTP 400 for invalid input. The contract defines the expected response.
- HTTP 200 does not prove invalid input was handled correctly.
- Do not accept HTTP 500 as correct without checking documented behaviour.
- Assert an `error` field only if the contract defines it.
- Use clear test names that describe invalid input.
- Keep test data independent and restore modified data when needed.

## Takeaway
Observe and record actual behaviour first. Compare it with the API specification, then write assertions from the expected behaviour.
