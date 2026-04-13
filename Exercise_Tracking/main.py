import requests
from datetime import datetime
import os

API_KEY = os.environ.get("API_KEY")
ENDPOINT = "https://api.api-ninjas.com/v1/caloriesburned"
SHEETY_END = os.environ.get("SHEETY_END")
SHEETY_USERNAME = os.environ.get("SHEETY_USERNAME")
SHEETY_PASSWORD = os.environ.get("SHEETY_PASSWORD")

today = datetime.now().strftime("%d/%m/%Y")
now = datetime.now().strftime("%X")

exercise = input("Which exercise did you do?: ")
duration = int(input("How many minutes did you do it?: "))

h = {
    "X-Api-Key": API_KEY
}
p = {
    "activity": exercise
}

response = requests.get(url=ENDPOINT, headers=h, params=p)
res = response.json()

if res:
    cph = res[0]['calories_per_hour']
    total_calories = (cph * duration) / 60
    
    sheety_p = {
        "workout": {
            "date": today,
            "time": now,
            "exercise": exercise.title(),
            "duration": duration,
            "calories": total_calories,
        }
    }
    
    sheety_post = requests.post(SHEETY_END, json=sheety_p, auth=(SHEETY_USERNAME, SHEETY_PASSWORD))
    print(sheety_post.text)
else:
    print("Couldn't find any exercise with that name.")