# Day 34: API Timeout Handling

## Objective

Understand how to handle request timeouts and connection errors when sending API requests using Python's `requests` library.

## Concepts Learned

### 1. Request timeout

A timeout defines how long the client waits for a response from the server.

Example:

```python
response = requests.get(
    "https://api.qaautomationlabs.com/v1/patients",
    timeout=5
)
```

The client waits up to 5 seconds for the request to complete.

### 2. Timeout exception

`requests.exceptions.Timeout` occurs when the request exceeds the configured timeout.

### 3. Connection error

`requests.exceptions.ConnectionError` occurs when the client cannot establish or maintain a connection.

### 4. Exception handling

Used `try` and `except` to handle different request exceptions.

```python
try:
    response = requests.get(url, timeout=5)

except requests.exceptions.ConnectionError:
    print("Unable to connect to the server.")

except requests.exceptions.Timeout:
    print("Request timed out.")
```

## Framework Update

Updated the `APIClient` timeout setting:

```python
TIMEOUT = 5
```

This sets the default timeout used by the API client methods.

## Test Execution

Run the timeout test:

```bash
pytest Patient_API_Framework/tests/test_timeout.py -v
```

## Key Takeaways

- A timeout does not mean the server is down.
- A connection error and a timeout are different exceptions.
- Setting a timeout prevents a request from waiting indefinitely.
- Exception handling helps manage network-related failures.

## Improvement for Future Tests

Use `pytest.raises()` to verify that the expected exception is raised. A test should not rely only on printing an error message.

## Day 34 Summary

Learned how to configure request timeouts and handle timeout and connection exceptions using Python's `requests` library.