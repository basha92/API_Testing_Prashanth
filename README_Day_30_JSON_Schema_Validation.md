# Day 30: API JSON Schema Validation

## Objective
Validate the structure and data types in an API JSON response using JSON Schema and pytest.

## API
- Base URL: `https://api.qaautomationlabs.com`
- Endpoint: `GET /v1/patients`
- Example query: `?page=1&limit=10`

## Concepts
- JSON objects, properties and data types
- Required fields
- JSON Schema validation
- Date and date-time formats
- `jsonschema.validate()` and `FormatChecker`

## Example schema
```python
PATIENT_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "mrn": {"type": "string"},
        "name": {"type": "string"},
        "dateOfBirth": {"type": "string", "format": "date"},
        "bloodType": {"type": "string"},
        "department": {"type": "string"},
        "status": {"type": "string"},
        "admittedAt": {"type": "string", "format": "date-time"}
    },
    "required": [
        "id", "mrn", "name", "dateOfBirth",
        "bloodType", "department", "status", "admittedAt"
    ]
}

PATIENTS_RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "data": {"type": "array", "items": PATIENT_SCHEMA}
    },
    "required": ["data"]
}
```

## Example validation
```python
from jsonschema import validate, FormatChecker

validate(
    instance=response.json(),
    schema=PATIENTS_RESPONSE_SCHEMA,
    format_checker=FormatChecker()
)
```

## QA notes
- Build schemas from the API contract, not just one sample response.
- Additional properties are allowed by default. Set `additionalProperties: False` only if the contract requires it.
- Do not define enum restrictions based only on sample values.
- HTTP success does not prove that the response body follows the required schema.

## Takeaway
Validate the HTTP response and the body structure, data types and formats against the API specification.
