#adding schema details for required fields

USER_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "username": {"type": "string"},
        "email": {"type": "string"}
    },
    "required": ["id", "name", "username", "email"]
}