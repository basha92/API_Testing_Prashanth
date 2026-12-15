import requests

class APIClient:
    BASE_URL = "https://jsonplaceholder.typicode.com"

    def __init__(self):
        self.headers = {
            "Content-Type": "application/json"
        }

    def get(self, endpoint, params=None):
        url = f"{self.BASE_URL}/{endpoint}"  #just pass the end point while calling the function
        response = requests.get(url,headers=self.headers, params=params, timeout=10)
        return response

    def post(self, endpoint, data):
            url = f"{self.BASE_URL}/{endpoint}"  #just pass the end point while calling the function
            response = requests.post(url,headers=self.headers, json=data,  timeout=10)
            return response

    def put(self, endpoint, data):
                url = f"{self.BASE_URL}/{endpoint}"  #just pass the end point while calling the function
                response = requests.put(url,headers=self.headers, json=data,  timeout=10)
                return response

    def delete(self, endpoint):
            url = f"{self.BASE_URL}/{endpoint}"  #just pass the end point while calling the function
            response = requests.delete(url,headers=self.headers,  timeout=10)
            return response