import requests
from twilio.rest import Client
import os

ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")
ALPHAVANTAGE_API_KEY = os.environ.get("STOCK_API_KEY")
NEWS_API_KEY = os.environ.get("NEWS_API_KEY")
TWILIO_PHONE_NUMBER = os.environ.get("TWILIO_NUM")
MY_PHONE_NUMBER = os.environ.get("MY_NUM")

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"

p = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK,
    "apikey": ALPHAVANTAGE_API_KEY,
}

r = requests.get(url="https://www.alphavantage.co/query", params=p)
r.raise_for_status()

data = r.json()["Time Series (Daily)"]
data_list = list(data.values())

yesterday = data_list[0]
yesterday_close = float(yesterday["4. close"])
day_before = data_list[1]
day_before_close = float(day_before["4. close"])

difference = abs(yesterday_close - day_before_close)
diff_percent = (difference / yesterday_close) * 100

if diff_percent >= 2:
    up_down = "🔺" if yesterday_close > day_before_close else "🔻"
    p_news = {
        "apiKey": NEWS_API_KEY,
        "qInTitle": COMPANY_NAME
    }

    r_news = requests.get(url="https://newsapi.org/v2/everything", params=p_news)
    articles = r_news.json()["articles"]
    three_articles = articles[:3]

    for article in three_articles:
        formatted_message = f"{STOCK}: {up_down}{round(diff_percent)}%\nHeadline: {article['title']}\nBrief: {article['description']}"

        client = Client(ACCOUNT_SID, AUTH_TOKEN)
        message = client.messages.create(
            body=formatted_message,
            from_=TWILIO_PHONE_NUMBER,
            to=MY_PHONE_NUMBER,
        )
        print(message.status)