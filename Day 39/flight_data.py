import os
import json
from dotenv import load_dotenv
load_dotenv()
import requests
FLIGHT_API = os.environ["FLIGHT_API_SERP"]
class FlightData:
    #This class is responsible for structuring the flight data.

    def __init__(self):
        self.api_key = os.environ["FLIGHT_API_KEY_SERP"]


    def make_req(self,arrival_id,re_date,de_date,departure_id):
        params ={
            "engine": "google_flights",
            "departure_id": departure_id,
            "arrival_id": arrival_id,
            "api_key":self.api_key,
            "currency": "GBP",
            "type": "1",
            "outbound_date": de_date,
            #"stops":"1",
            "return_date":re_date,
            "gl": "uk",
            "hl": "en",
        }
        print(f"outbound: {de_date}, return: {re_date}")
        response = requests.get(url=FLIGHT_API,params=params)
        data = response.json()

        best_flight = data.get("best_flights",[])
        if not best_flight:
            return None
        else:
            cheap_flight = min(best_flight,key=lambda x : x["price"])
            return cheap_flight







