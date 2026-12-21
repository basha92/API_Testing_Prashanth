PATIENT_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {
            "type": "integer"
        },
        "mrn": {
            "type": "string"
        },
        "name": {
            "type": "string"
        },
        "dateOfBirth": {
            "type": "string",
            "format": "date"
        },
        "bloodType": {
            "type": "string"
        },
        "department": {
            "type": "string"
        },
        "status": {
            "type": "string"
        },
        "admittedAt": {
            "type": "string",
            "format": "date-time"
        }
    },
    "required": [
        "id",
        "mrn",
        "name",
        "dateOfBirth",
        "bloodType",
        "department",
        "status",
        "admittedAt"
    ]
}

PATIENTS_RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "data": {
            "type": "array",   #use this when validating large no of data like 10 0r more users
            "items": PATIENT_SCHEMA
        }
    },
    "required": ["data"]
}