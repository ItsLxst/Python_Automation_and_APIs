import requests
from datetime import datetime, timezone
import smtplib
import time
import os

MY_LAT = float(os.environ.get("MY_LAT"))
MY_LONG = float(os.environ.get("MY_LONG"))
MY_COORD = (MY_LAT, MY_LONG)
MY_EMAIL = os.environ.get("MY_EMAIL")
PASSWORD = os.environ.get("EMAIL_PASSWORD")
TO_ADDRESS = os.environ.get("TO_ADDRESS")

parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0
}

response = requests.get(url="https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

def coordination_comparison():
    return abs(MY_COORD[0] - iss[0]) <= 5 and abs(MY_COORD[1] - iss[1]) <= 5


def is_dark():
    return time_now.hour <= sunrise or time_now.hour >= sunset

while True:
    time.sleep(60)

    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_longtitude = float(data["iss_position"]["longitude"])
    iss_latitude = float(data["iss_position"]["latitude"])
    iss = (iss_latitude, iss_longtitude)

    time_now = datetime.now(timezone.utc)

    if coordination_comparison() and is_dark():
        with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
            smtp.starttls()
            smtp.login(MY_EMAIL, PASSWORD)
            smtp.sendmail(from_addr=MY_EMAIL,to_addrs=TO_ADDRESS,msg="Subject:LOOK UP!\n\n The ISS is above you in the sky!")