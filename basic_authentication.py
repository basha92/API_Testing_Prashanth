import requests

response = requests.get(
    "https://httpbin.org/basic-auth/testuser/testpass",
    auth=("testuser", "testpass"),
    timeout=10
)

print(response.status_code)
print(response.json())