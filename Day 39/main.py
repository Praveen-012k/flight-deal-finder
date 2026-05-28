#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.
from data_manager import DataManager
from flight_search import FlightSearch
from datetime import datetime ,timedelta
from flight_data import FlightData
from notification_manager import NotificationManager

DEPARTURE_CON_CODE = "LHR"
data_manager = DataManager()

sheet_data = data_manager.get_destination_data()
# sheet_data = [
#     {"city": "Paris", "iataCode": "CDG", "lowestPrice": 100},
#     {"city": "Berlin", "iataCode": "BER", "lowestPrice": 150},
# ]

flight_search = FlightSearch()

if sheet_data[0]["iataCode"] == "":

   for data in sheet_data:
       data["iataCode"] = flight_search.get_destination(data["city"])
       print(sheet_data)
   data_manager.sheet_data = sheet_data
   data_manager.update_data()



flight_data = FlightData()
notification = NotificationManager()


for des_data in sheet_data:
    print(f"Searching: {DEPARTURE_CON_CODE} → {des_data['iataCode']} | City: {des_data['city']}")
    de_date = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
    re_date = (datetime.now() + timedelta(days=8)).strftime("%Y-%m-%d")
    req = flight_data.make_req(des_data["iataCode"], re_date, de_date, DEPARTURE_CON_CODE)
    if req is None:
        continue

    if req["price"] < des_data["lowestPrice"]:
        cheapest_price = req["price"]
        notification.send_message(req["price"],de_date,re_date,DEPARTURE_CON_CODE,des_data["iataCode"])

        print(f"Lower price found for {des_data['city']}! £{req['price']}")








