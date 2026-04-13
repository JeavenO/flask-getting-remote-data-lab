import requests
import json

class GetRequester:
    def __init__(self, url):
        """
        Initialize with a URL.
        """
        self.url = url

    def get_response_body(self):
        """
        Send a GET request to the URL and return the raw response text.
        """
        response = requests.get(self.url)
        response.raise_for_status()  # raises an error if request fails
        return response.text

    def load_json(self):
        """
        Convert the response body into JSON and return it as Python data.
        """
        response_text = self.get_response_body()
        return json.loads(response_text)
