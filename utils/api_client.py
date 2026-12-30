import requests

class APIClient:
    #BASE_URL = "https://jsonplaceholder.typicode.com"
    TIMEOUT = 5
    #auth=None - Accepts optional Basic Authentication credentials
    #headers=None - Accepts optional session headers
    #self.session.auth - Applies Basic Authentication to session requests
    #self.session.headers.update() - Applies common headers to session requests

    def __init__(self, base_url, auth=None, headers=None):
        self.session = requests.Session()
        self.base_url = base_url.rstrip("/")  #Allows the client to connect to different APIs

        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })
        if headers:
            self.session.headers.update(headers)

        if auth:
            self.session.auth = auth

    def get(self, endpoint, params=None, headers=None):

        url = f"{self.base_url}/{endpoint.lstrip('/')}"  #just pass the end point while calling the function

        response = self.session.get(
            url,
            params=params,
            headers=headers,
            timeout=self.TIMEOUT)
        
        return response

    def post(self, endpoint, data, headers=None):

        url = f"{self.base_url}/{endpoint.lstrip('/')}"  #just pass the end point while calling the function

        response = self.session.post(
            url,
            json=data,
            headers= headers,
            timeout=self.TIMEOUT)
        
        return response

    def put(self, endpoint, data, headers = None):

        url = f"{self.base_url}/{endpoint.lstrip('/')}"  #just pass the end point while calling the function

        response = self.session.put(
            url,
            json=data,
            headers=headers,
            timeout=self.TIMEOUT)
        
        return response

    def delete(self, endpoint):

        url = f"{self.base_url}/{endpoint.lstrip('/')}"  #just pass the end point while calling the function

        response = self.session.delete(
            url,
            timeout=self.TIMEOUT)
        
        return response

    #day 26 - patch
    def patch(self, endpoint, data, headers = None):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        response = self.session.patch(
            url,
            json=data,
            headers = headers,
            timeout=self.TIMEOUT
        )

        return response