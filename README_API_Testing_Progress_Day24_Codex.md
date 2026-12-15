# Day 24 and API Testing Progress

## Purpose

This README records the API-testing work covered through the Day 22–24 lessons and the Codex troubleshooting conversations shared on 15 December 2026.

The goal is to avoid repeating topics that have already been practised and to identify the next skills to learn.

---

## 1. API Testing Topics Covered

### Day 22: API testing fundamentals

Topics covered in the learning sessions:

- What an API is and how REST APIs work.
- HTTP methods: GET, POST, PUT, PATCH, and DELETE.
- Common HTTP status codes, including 200, 201, 204, 400, 401, 403, 404, and 500.
- Sending GET and POST requests with Python's `requests` library.
- Checking response status codes and JSON data.
- Testing a missing resource that returns 404.
- Using a pytest fixture for a shared API base URL.

### Day 23: Response validation and error handling

Topics covered:

- Checking response fields and data types.
- Validating nested JSON objects.
- Sending query parameters.
- Handling request timeouts.
- Understanding common `requests` exceptions.
- Using `raise_for_status()`.
- Using `pytest.raises()` to check expected exceptions.
- Parameterizing tests for multiple user IDs.
- Running the test suite with pytest.

Recorded test result from the Day 23 work:

```text
11 passed in 7.08s
```

### Day 24: Reusable API client

Topics covered in the Day 24 lesson:

- Moving request logic into a reusable `APIClient` class.
- Using `requests.Session()`.
- Creating a pytest fixture that provides the API client.
- Closing the session during fixture teardown.
- Adding common request headers.
- Understanding where authentication headers fit into an API client.
- Keeping API request logic separate from test assertions.

The Day 24 lesson also included a project structure with an API client, `conftest.py`, pytest configuration, and separate test files.

---

## 2. Additional Topics Practised in Codex

The following items come from the Codex troubleshooting conversations.

### Running pytest

Command issue:

```powershell
python -m tests\test_users_api.py -v -s
```

The correction was:

```powershell
python -m pytest tests/test_users_api.py -v -s
```

Key point:

- `python -m` expects a Python module name.
- For pytest test files, use `python -m pytest <test-file>`.
- `-v` gives verbose output.
- `-s` displays print output.

### Virtual environment and pip

A pip launcher error showed that the virtual environment still referred to an old project path.

The suggested repair steps were:

```powershell
deactivate
Remove-Item -Recurse -Force .venv
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

A later error showed that Python could not read `.venv\pyvenv.cfg` on the F: drive. The suggested checks were:

```powershell
Get-Location
Test-Path .\requirements.txt
Test-Path .\.venv\pyvenv.cfg
Get-Content .\.venv\pyvenv.cfg
```

Key points:

- Use `python -m pip` to run pip through the active Python interpreter.
- A virtual environment may need to be recreated if it points to an old location.
- A drive or network connection problem can prevent Python from reading environment files.

### GitHub Actions workflow location

The workflow file must be inside the `.github/workflows` folder at the root of the Git repository.

If `API_Full_Prashanth` is the Git repository:

```text
API_Full_Prashanth/
└── .github/
    └── workflows/
        └── regression_suite.yml
```

If `Python_Learning` is the Git repository and `API_Full_Prashanth` is only a subfolder:

```text
Python_Learning/
└── .github/
    └── workflows/
        └── regression_suite.yml
```

The repository root is the folder that contains the `.git` directory.

### GitHub Actions Python version issue

The workflow could not find Python 3.9 on the Ubuntu 26.04 runner.

The suggested configuration was:

```yaml
jobs:
  regression:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: "3.9"
```

Key points:

- `runs-on` selects the GitHub Actions runner image.
- `python-version` selects the Python version to install.
- A Python version must be available for the selected runner.
- After changing a workflow, commit and push the change before rerunning it in GitHub Actions.

### PUT request test

The test used `post()` when it was meant to send a PUT request.

The corrected test call was:

```python
response_put = api_client.put("users/1", updated_data)
```

The API client also needed a PUT method that sends a PUT request:

```python
def put(self, endpoint, data):
    url = f"{self.BASE_URL}/{endpoint}"
    return requests.put(url, headers=self.headers, json=data)
```

Key points:

- The test must call the method that matches the intended HTTP operation.
- The API client method must send the correct HTTP verb.
- JSONPlaceholder simulates updates. A successful response does not mean the resource was permanently changed on the server.

### JSON test data fixture and file paths

A fixture tried to load `test_data.json` from the wrong folder.

The original path was:

```python
json_file_path = Path(__file__).parent / "test_data.json"
```

The corrected path, based on the file being inside a `data` folder, was:

```python
json_file_path = Path(__file__).parent / "data" / "test_data.json"
```

The fixture returned a dictionary. The test needed to access the selected record by key:

```python
updated_data = load_test_data["new_user"].copy()
```

Key points:

- Build file paths from `Path(__file__).parent` when the path should be relative to the current Python file.
- Confirm the actual folder structure before building the path.
- A dictionary is accessed by key, not called like a function.
- `.copy()` makes a separate dictionary before changing its values.

### HTML test report

The Codex output showed an HTML report generated by the test run:

```text
reports/report_2026-12-13_23-51-01.html
```

This shows that HTML reporting was part of the test workflow. The conversation does not show the report configuration or a review of the report contents.

---

## 3. Estimated API Testing Coverage

This is a practical estimate based on the lessons and troubleshooting conversations shared. It is not a formal course-completion certificate.

| Learning area | Coverage estimate | Evidence |
|---|---|---|
| REST and HTTP basics | Covered | Day 22 methods and status codes |
| GET and POST | Covered at beginner level | Day 22 exercises |
| Response and JSON validation | Covered | Day 23 field, type, and nested JSON checks |
| Query parameters | Covered | Day 23 parameter test |
| Error and timeout handling | Covered at beginner level | Day 23 exception tests |
| pytest fixtures and parameterization | Covered at beginner level | Day 22–23 and JSON fixture work |
| Reusable API client | Introduced and practised | Day 24 lesson |
| PUT requests | Practised | Codex correction to the test and client method |
| JSON-driven test data | Practised at beginner level | Fixture loading and dictionary access |
| HTML reporting | Introduced | Generated report path appeared in test output |
| GitHub Actions CI | Practised at setup level | Workflow location and Python runner troubleshooting |
| Virtual environment management | Practised | Recreating `.venv` and using `python -m pip` |

### Overall estimate

You have covered about **4 to 5 days' worth of API-testing learning and practice**:

1. API fundamentals and basic requests.
2. Response validation and error handling.
3. Reusable API client and pytest fixtures.
4. PUT requests and JSON-driven test data.
5. Basic reporting and GitHub Actions setup.

The fifth area is a partial extension, not a full day of advanced CI/CD training.

---

## 4. Topics Not Yet Proven as Covered

The shared conversations do not show complete practice of these areas:

- PATCH and DELETE request tests.
- Full CRUD test coverage with independent assertions.
- Authentication flows such as Basic Auth, API keys, and Bearer tokens.
- Request and response schema validation.
- Reusable handling of headers, query parameters, path parameters, and payloads.
- API testing with mocks and controlled responses.
- Testing negative cases beyond a missing resource and request errors.
- Environment-based configuration for dev, test, and production endpoints.
- Secrets management in GitHub Actions.
- Running the full suite in CI and reviewing a successful workflow run.
- Database checks or API-to-database validation.
- Contract testing and API test design for a real application.

These should remain in the learning plan.

---

## 5. Recommended Plan

Do not repeat Days 22–24 from the beginning. Review the existing code and make sure you can explain it without following a tutorial.

Before moving on, confirm that you can:

- [ ] Explain GET, POST, PUT, PATCH, and DELETE.
- [ ] Explain the difference between a status-code check and response-body validation.
- [ ] Write a test that validates nested JSON.
- [ ] Use `pytest.raises()` for an expected exception.
- [ ] Explain how a pytest fixture provides and closes an API client.
- [ ] Explain why `requests.Session()` is useful.
- [ ] Load test cases from a JSON file.
- [ ] Run a test file and the full test suite.
- [ ] Explain where a GitHub Actions workflow must be stored.
- [ ] Read a workflow run and identify a setup failure.

Then continue with the gaps, in this order:

1. Complete CRUD testing: GET, POST, PUT, PATCH, and DELETE.
2. Authentication and authorization.
3. Schema validation and stronger response checks.
4. Mocking and reliable tests that do not depend on a live network.
5. Environment configuration and secrets.
6. GitHub Actions: run the suite, publish reports, and review failures.
7. Database validation and more advanced API test design.

---

## 6. Important Notes

- The Codex conversations show troubleshooting and corrections. They do not show every final code file or prove that every suggested change was completed.
- The GitHub Actions examples were suggested fixes. The conversations do not confirm a successful workflow run after those changes.
- The HTML report path confirms that a report file was generated, but the report contents were not reviewed here.
- JSONPlaceholder simulates some write operations. Do not treat its PUT or POST response as proof that data was permanently stored.

**Suggested status:** API testing Days 22–24 covered at beginner-to-intermediate level; additional CRUD, data-driven testing, reporting, and CI setup practised. Continue with advanced API testing rather than repeating the same lessons.
