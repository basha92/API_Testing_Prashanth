#adding schema details for required fields

'''
Example structure to validate:

  {
    "id": 1,
    "name": "Leanne Graham",
    "username": "Bret",
    "email": "Sincere@april.biz",
    "address": {
      "street": "Kulas Light",
      "suite": "Apt. 556",
      "city": "Gwenborough",
      "zipcode": "92998-3874",
      "geo": {
        "lat": "-37.3159",
        "lng": "81.1496"
      }
    },
    "phone": "1-770-736-8031 x56442",
    "website": "hildegard.org",
    "company": {
      "name": "Romaguera-Crona",
      "catchPhrase": "Multi-layered client-server neural-net",
      "bs": "harness real-time e-markets"
    }
'''


#This schema is for anoterwebsite api lient class.
USER_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "username": {"type": "string"},
        "email": {"type": "string"},
        "address": {
            "type": "object",
            "properties": {
              "street": {"type": "string"},
              "suite": {"type": "string"},
              "city": {"type": "string"},
              "zipcode": {"type": "string"},
              "geo": {
                  "type": "object",
                    "properties": {
                "lat": {"type": "string"},
                "lng": {"type": "string"}
                    }
                }
            }
        }
    },
    "required": ["id", "name", "username", "email", "address"]
}
