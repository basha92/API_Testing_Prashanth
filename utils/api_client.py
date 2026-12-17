import requests

class APIClient:
    BASE_URL = "https://jsonplaceholder.typicode.com"
    TIMEOUT = 10

    def __init__(self):
        self.session = requests.Session()

        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

    def get(self, endpoint, params=None, headers=None):
        url = f"{self.BASE_URL}/{endpoint}"  #just pass the end point while calling the function
        response = self.session.get(
            url,
            params=params,
            headers=headers,
            timeout=self.TIMEOUT)
        return response

    def post(self, endpoint, data):
        url = f"{self.BASE_URL}/{endpoint}"  #just pass the end point while calling the function
        response = self.session.post(
            url,
            json=data,
            timeout=self.TIMEOUT)
        return response

    def put(self, endpoint, data):
        url = f"{self.BASE_URL}/{endpoint}"  #just pass the end point while calling the function
        response = self.session.put(
            url,
            json=data,
            timeout=self.TIMEOUT)
        return response

    def delete(self, endpoint):
        url = f"{self.BASE_URL}/{endpoint}"  #just pass the end point while calling the function
        response = self.session.delete(
            url,
            timeout=self.TIMEOUT)
        return response

    #day 26 - patch
    def patch(self, endpoint, data):
        url = f"{self.BASE_URL}/{endpoint}"

        response = self.session.patch(
            url,
            json=data,
            timeout=self.TIMEOUT
        )

        return response