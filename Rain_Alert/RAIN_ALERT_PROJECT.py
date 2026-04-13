import requests
import os
from twilio.rest import Client

ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")
API_KEY = os.environ.get("OWM_API_KEY")
LATITUDE = os.environ.get("MY_LAT")
LONGITUDE = os.environ.get("MY_LON")
TWILIO_NUM = os.environ.get("TWILIO_PHONE_NUM")
MY_NUM = os.environ.get("MY_PHONE_NUM")

ENDPOINT = "https://api.openweathermap.org/data/2.5/forecast"

parameters = {
    "lat": LATITUDE,
    "lon": LONGITUDE,
    "appid": API_KEY,
    "cnt": 4
}

response = requests.get(ENDPOINT, params=parameters)
response.raise_for_status()
print(response.status_code)

weather_data = response.json()

will_rain = False

for i in weather_data["list"]:
    if i["weather"][0]["id"] < 700:
        will_rain = True

if will_rain:
    client = Client(ACCOUNT_SID, AUTH_TOKEN)
    message = client.messages.create(
        body="It'll rain, Bring an umbrella! ☂️",
        from_=TWILIO_NUM,
        to=MY_NUM,
    )
    print(message.status)