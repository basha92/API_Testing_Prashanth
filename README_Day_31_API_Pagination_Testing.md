# Day 31: API Pagination Testing

## Objective
Test API pagination using query parameters and verify records across pages.

## API
- Base URL: `https://api.qaautomationlabs.com`
- Endpoint: `GET /v1/patients`
- Query parameters: `page` and `limit`

## Concepts
- Page number and page size
- Sending query parameters with Requests using `params=`
- Checking record count and pagination metadata
- Comparing records across pages
- Detecting duplicate records

## Example request
```python
params = {"page": 1, "limit": 10}
response = patient_api_client.get("/v1/patients", params=params)
```

## Example test
```python
def test_get_patients_first_page(patient_api_client):
    response = patient_api_client.get(
        "/v1/patients",
        params={"page": 1, "limit": 10}
    )

    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert isinstance(data["data"], list)
    assert len(data["data"]) <= 10
```

## Compare records across pages
```python
ids_page_1 = {p["id"] for p in page_1.json()["data"]}
ids_page_2 = {p["id"] for p in page_2.json()["data"]}
assert ids_page_1.isdisjoint(ids_page_2)
```
This assumes the dataset stays stable during the test and the API contract requires non-overlapping pages.

## Observed behaviour
During practice, `page=0`, `limit=0`, `page=-1` and `limit=-1` returned HTTP 200 and defaulted to page 1 with a page size of 10.

Observed metadata:
- `page=1`
- `pageSize=10`
- `totalItems=35`
- `totalPages=4`
- `hasNext=true`
- `hasPrev=false`

These are observations, not confirmed requirements. Check the API specification or ask the API owner before treating them as expected results.

## Takeaway
Check records, page size, metadata and behaviour across pages. Compare invalid-input behaviour with the API contract.
