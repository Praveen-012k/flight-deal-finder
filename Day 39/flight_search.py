import  requests
import os
from dotenv import load_dotenv
load_dotenv()



FLIGHT_API = os.environ["FLIGHT_API"]
class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    def __init__(self):
        self.flight_api_key = os.environ["FLIGHT_API_KEY"]



    def get_destination(self,city_name):
        params = {
            "api_key": self.flight_api_key,
            "q": city_name
        }

        data = requests.get(url=FLIGHT_API, params=params)
        data = data.json()
        return data["response"]["cities"][0]["city_code"]









