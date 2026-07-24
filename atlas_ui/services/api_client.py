"""
Generic FastAPI Client
"""

import requests

from config.settings import (
    API_BASE_URL,
    API_TIMEOUT,
)


class APIClient:

    def __init__(self):

        self.base_url = API_BASE_URL

    def get(self, endpoint):

        response = requests.get(

            f"{self.base_url}/{endpoint}",

            timeout=API_TIMEOUT,

        )

        response.raise_for_status()

        return response.json()

    def post(self, endpoint, data):

        response = requests.post(

            f"{self.base_url}/{endpoint}",

            json=data,

            timeout=API_TIMEOUT,

        )

        response.raise_for_status()

        return response.json()

    def put(self, endpoint, data):

        response = requests.put(

            f"{self.base_url}/{endpoint}",

            json=data,

            timeout=API_TIMEOUT,

        )

        response.raise_for_status()

        return response.json()

    def delete(self, endpoint):

        response = requests.delete(

            f"{self.base_url}/{endpoint}",

            timeout=API_TIMEOUT,

        )

        response.raise_for_status()

        return response.json()