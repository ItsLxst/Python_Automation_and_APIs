import requests
from datetime import datetime, timezone
import smtplib
import time
import os

MY_LAT = float(os.environ.get("MY_LAT"))
MY_LONG = float(os.environ.get("MY_LONG"))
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

while True:
    time.sleep(60)

    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_longtitude = float(data["iss_position"]["longitude"])
    iss_latitude = float(data["iss_position"]["latitude"])

    time_now = datetime.now(timezone.utc)

    if MY_LONG - 5.0 <= iss_longtitude <= MY_LONG + 5.0 and MY_LAT - 5.0 <= iss_latitude <= MY_LAT + 5.0:
        if time_now.hour >= sunset or time_now.hour < sunrise:
            with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
                smtp.starttls()
                smtp.login(user=MY_EMAIL, password=PASSWORD)
                smtp.sendmail(
                    from_addr=MY_EMAIL,
                    to_addrs=TO_ADDRESS,
                    msg="Subject:ISS Notification\n\n Look up! You can see ISS"
                )