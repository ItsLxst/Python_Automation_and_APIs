# 📈 Stock Price Alert & News Monitor

This project monitors daily stock price movements for a specific symbol (e.g., Tesla). If the price fluctuates by 2% or more compared to the previous day's closing, the script fetches the top 3 related news articles and sends a detailed summary via SMS using the Twilio API.

### 🛠 Features

- **Stock Data:** Fetches real-time daily closing prices via **Alpha Vantage API**.
- **News Integration:** Retrieves the latest business headlines using **News API** when significant volatility is detected.
- **SMS Alerts:** Sends formatted alerts including price change percentage (🔺/🔻) and news snippets via **Twilio**.
- **Environment Security:** Uses OS environment variables to keep sensitive API credentials secure.

### 🚀 How to Run

1. **Install Dependencies:**
   ```bash
   pip install requests twilio
   ```

2. **Set Environment Variables:**

Ensure the following keys are set in your environment:

- TWILIO_ACCOUNT_SID
- TWILIO_AUTH_TOKEN
- STOCK_API_KEY
- NEWS_API_KEY
- TWILIO_NUM
- MY_NUM

3. **Execute the Script:**

```bash
python MONITORING_STOCK_PROJECT.py
```