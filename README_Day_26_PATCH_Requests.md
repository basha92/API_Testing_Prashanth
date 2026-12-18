# Day 26: PATCH Requests in API Testing

## Goal
Extend the reusable API client to support HTTP `PATCH` requests and write pytest tests for partial updates. This builds on the `requests.Session()` API client from Day 25.

## Topics covered
- Difference between `PUT` and `PATCH`
- Adding a reusable `patch()` method to `APIClient`
- Sending JSON data with `requests.Session.patch()`
- Validating response status codes and response fields
- Exploring an empty PATCH payload
- Running the full pytest suite

## PUT vs PATCH

| Method | Purpose | Example |
|---|---|---|
| `PUT` | Replace a resource with the supplied representation | Update all user details |
| `PATCH` | Apply a partial update to selected fields | Update only a user's email |

Example resource:

```json
{
  "id": 101,
  "name": "Arun",
  "age": 35,
  "department": "Orthopedics"
}
```

A partial update to the age could send only:

```json
{
  "age": 36
}
```

The intended partial-update behavior is to change the supplied field without replacing the other fields.

## API client implementation

Add this method inside the existing `APIClient` class in `utils/api_client.py`:

```python
def patch(self, endpoint, data):
    url = f"{self.BASE_URL}/{endpoint}"

    response = self.session.patch(
        url,
        json=data,
        timeout=self.TIMEOUT
    )

    return response
```

The client now supports `get()`, `post()`, `put()`, `patch()`, and `delete()`.

## Example pytest test

Create `tests/test_patch_users.py`:

```python
def test_patch_user(api_client):
    update_data = {
        "email": "arun.updated@example.com"
    }

    response = api_client.patch(
        "users/1",
        update_data
    )

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["id"] == 1
    assert response_data["email"] == "arun.updated@example.com"
```

This test checks that the API accepts the PATCH request and returns the requested email value.

## Empty-payload test

Use this to inspect how the API handles an empty payload:

```python
def test_patch_user_with_empty_data(api_client):
    response = api_client.patch(
        "users/1",
        {}
    )

    print(response.status_code)
    print(response.json())
```

Do not assume an empty payload must return `400`. The expected status code depends on the API's documented contract. In a production test, replace the print statements with assertions based on that contract.

## Run the tests

Run from the repository root:

```powershell
python -m pytest tests -v -s -p no:cacheprovider
```

## JSONPlaceholder limitation

JSONPlaceholder simulates POST, PUT, and PATCH responses. It does not permanently save changes to the underlying data. A successful PATCH response confirms what the test API returned, not that a stored user record was permanently changed.

## Day 26 completion checklist

- [x] Added `patch()` to the reusable API client.
- [x] Tested a partial update to a user's email.
- [x] Tested a partial update to another user's username.
- [x] Checked the response status and updated fields.
- [x] Sent an empty PATCH payload and inspected the response.
- [x] Ran the full pytest suite.
- [x] Completed Day 26 and pushed the work to GitHub.

## Key takeaways

1. `PUT` and `PATCH` are not interchangeable. Use `PUT` for replacement and `PATCH` for partial updates.
2. The API client should call the matching HTTP method. For PATCH, use `self.session.patch()`.
3. Send JSON request data with the `json` argument.
4. Validate both the status code and the response body.
5. Derive expected results from the API contract. Do not assume every API handles empty payloads in the same way.
6. A simulated API response is not proof of persistent data changes.

## Next lesson: Day 27

**API authentication**
- Basic authentication
- API key authentication
- Bearer token authentication
- Authentication headers with `requests.Session()`
- Positive and negative authentication tests
