from dotenv import load_dotenv
import os
from twilio.rest import Client
load_dotenv()
class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    def __init__(self):
        self.account_sid = os.environ["AC_SID"]
        self.auth_token = os.environ["AUTH_TOKEN"]
        self.twilio_num = os.environ["TW_NUM"]
        self.my_num=os.environ["MY_NUM"]

    def send_message(self,price,dep_date,ret_date,de_iata,arr_iata):
        client = Client(self.account_sid,self.auth_token)
        message = client.messages.create(from_=self.twilio_num,
                                         to=self.my_num,
                                         body=f"Low price alert! only ${price} to fly from {de_iata} to "
                                              f"{arr_iata} on {dep_date} until {ret_date}")
