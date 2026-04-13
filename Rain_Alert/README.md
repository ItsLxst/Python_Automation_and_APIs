# ☔ Rain Alert & Umbrella Reminder

This project provides a weather notification service that checks the local forecast for rain. If rain is predicted within the next 12 hours, the script automatically sends an SMS reminder to your phone via the Twilio API, ensuring you never leave home without an umbrella.

### 🛠 Features

- **Weather Forecasting:** Fetches real-time weather data using the OpenWeatherMap API.
- **Smart Detection:** Analyzes weather condition codes; any code below 700 (indicating rain or snow) triggers an alert.
- **Automated SMS:** Sends a "Bring an umbrella! ☂️" notification using Twilio.
- **Location Based:** Uses specific latitude and longitude coordinates for precise local alerts.

### 🚀 How to Run

1. **Install Dependencies:**
   ```bash
   pip install requests twilio
   ```
2. **Set Environment Variables:**

Ensure the following keys are configured in your system environment:

- TWILIO_ACCOUNT_SID
- TWILIO_AUTH_TOKEN
- OWM_API_KEY (OpenWeatherMap)
- MY_LAT & MY_LON (Your coordinates)
- TWILIO_PHONE_NUM
- MY_PHONE_NUM

3. **Execute the Script:**

```bash
python RAIN_ALERT_PROJECT.py
```