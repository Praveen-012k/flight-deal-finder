import requests
from requests.auth import HTTPBasicAuth
import os
from dotenv import load_dotenv
load_dotenv()

SHEETY_GET_ENDPOINT = os.environ["SHEETY_GET_ENDPOINT"]
SHEETY_PRICES_ENDPOINT = os.environ["SHEETY_PRICES_ENDPOINT"]
class DataManager:
    #This class is responsible for talking to the Google Sheet.
    def __init__(self):
        self.sheet_data = {}
        self.sheety_username = os.environ["SHEETY_USERNAME"]
        self.sheety_password = os.environ["SHEETY_PASSWORD"]
        self.authorization = HTTPBasicAuth(username=self.sheety_username,password=self.sheety_password)




    def get_destination_data(self):

        sheet_response = requests.get(url=SHEETY_GET_ENDPOINT,auth=self.authorization)

        data = sheet_response.json()
        print(data)
        self.sheet_data = data["prices"]
        return self.sheet_data

    def update_data(self):
        for city in self.sheet_data:
            new_data = {
                "price":{
                    "iataCode":city["iataCode"]
                }
            }
            response = requests.put(url=f"{SHEETY_PRICES_ENDPOINT}{city["id"]}",json=new_data,auth=self.authorization)
            print(response.text)

