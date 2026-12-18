# Day 27: API Authentication

## Goal
Understand common API authentication methods and learn to pass optional request headers through the reusable API client.

## Topics covered
- Why APIs use authentication
- Basic authentication
- API key authentication
- Bearer token authentication
- HTTP `401 Unauthorized`
- Passing optional headers to a reusable GET method
- Testing valid and invalid Basic Authentication credentials

## 1. Why APIs need authentication
Authentication helps an API verify the identity of a requester before it grants access to protected resources.

- **Authentication:** Who are you?
- **Authorization:** What are you allowed to access?

## 2. Basic authentication
Basic Authentication sends a username and password with an HTTP request.

```python
import requests

response = requests.get(
    "https://httpbin.org/basic-auth/testuser/testpass",
    auth=("testuser", "testpass"),
    timeout=10
)

print(response.status_code)
print(response.json())
```

Expected successful response:

```text
200
{'authenticated': True, 'user': 'testuser'}
```

The `auth` parameter tells Requests to use HTTP Basic Authentication.

**Security note:** Basic Authentication encodes credentials using Base64. Base64 is not encryption. Use HTTPS and do not expose real credentials in source code, logs, or Git commits.

## 3. API key authentication
Some APIs require an API key. The API documentation specifies how the key must be sent. A common approach is to send it in a request header.

```python
import requests

headers = {
    "X-API-Key": "your_api_key"
}

response = requests.get(
    "https://example.com/api/patients",
    headers=headers,
    timeout=10
)

print(response.status_code)
```

`X-API-Key` is an example header name. The actual name and format depend on the API.

## 4. Bearer token authentication
Many APIs use access tokens. After a client obtains a token, it sends the token in the `Authorization` header.

```python
import requests

token = "your_access_token"

headers = {
    "Authorization": f"Bearer {token}"
}

response = requests.get(
    "https://example.com/api/patients",
    headers=headers,
    timeout=10
)

print(response.status_code)
```

Treat the token as a secret.

## 5. Update the reusable APIClient GET method

### Before

```python
def get(self, endpoint, params=None):
    url = f"{self.BASE_URL}/{endpoint}"

    response = self.session.get(
        url,
        params=params,
        timeout=self.TIMEOUT
    )

    return response
```

### After

```python
def get(self, endpoint, params=None, headers=None):
    url = f"{self.BASE_URL}/{endpoint}"

    response = self.session.get(
        url,
        params=params,
        headers=headers,
        timeout=self.TIMEOUT
    )

    return response
```

### What changed?
- `headers=None` makes custom headers optional.
- `headers=headers` passes supplied headers to the request.
- Existing calls such as `api_client.get("users/1")` still work.
- Calls can now supply authentication or other request headers.

### Usage examples

Without custom headers:

```python
response = api_client.get("users/1")
```

With an API key:

```python
headers = {"X-API-Key": "dummy_api_key"}
response = api_client.get("users/1", headers=headers)
```

With a Bearer token:

```python
headers = {"Authorization": "Bearer dummy_access_token"}
response = api_client.get("users/1", headers=headers)
```

JSONPlaceholder does not validate these credentials, so it cannot prove that API key or Bearer token authentication works.

**Implementation note:** The current `APIClient.get()` joins `BASE_URL` and `endpoint`. Do not pass a full URL such as `https://httpbin.org/...` as the endpoint unless you change the client to support full URLs. Use direct `requests.get()` for the HTTPBin examples.

## 6. Basic Authentication pytest examples

Create `tests/test_authentication.py`:

```python
import requests


def test_basic_auth_success():
    response = requests.get(
        "https://httpbin.org/basic-auth/testuser/testpass",
        auth=("testuser", "testpass"),
        timeout=10
    )

    assert response.status_code == 200
    assert response.json()["authenticated"] is True
    assert response.json()["user"] == "testuser"


def test_basic_auth_invalid_password():
    response = requests.get(
        "https://httpbin.org/basic-auth/testuser/testpass",
        auth=("testuser", "wrongpass"),
        timeout=10
    )

    assert response.status_code == 401
```

Expected behavior:

| Test case | Expected status |
|---|---:|
| Correct username and password | `200` |
| Incorrect password | `401` |

HTTPBin is an external service. These tests require an internet connection and may be affected by service availability.

## 7. Run the tests

From the project root:

```powershell
python -m pytest tests/test_authentication.py -v -s -p no:cacheprovider
```

To run the full suite:

```powershell
python -m pytest tests -v -s -p no:cacheprovider
```

## 8. Security practices
- Never commit real passwords, API keys, or access tokens to GitHub.
- Do not print secrets in test output or logs.
- Use HTTPS for requests that carry credentials.
- Use dummy credentials only in practice examples.
- Store real secrets outside source code, such as in environment variables or a secure secrets manager.

## Day 27 completion checklist
- [ ] Run the Basic Authentication success test.
- [ ] Run the invalid-password test and verify the `401` response.
- [ ] Change the username and inspect the response.
- [ ] Create an API key header dictionary using a dummy key.
- [ ] Create a Bearer token header dictionary using a dummy token.
- [ ] Update `APIClient.get()` to accept optional headers.
- [ ] Run the existing GET tests and check for regressions.
- [ ] Run the full pytest suite.

## Key takeaways
1. Basic Authentication sends a username and password with the request.
2. API keys and Bearer tokens are commonly sent in request headers, but the exact format depends on the API.
3. HTTP `401` means authentication is missing or has failed.
4. Base64 encoding is not encryption.
5. Adding `headers=None` to `APIClient.get()` allows custom headers without breaking existing calls.
6. Use a service that actually validates credentials when testing authentication. Sending a dummy header to JSONPlaceholder does not test authentication.

## Next lesson
**Day 28: Authentication in a reusable API test framework**

A useful next step is to centralize authentication setup, keep secrets out of source code, and test protected endpoints with valid and invalid credentials.
