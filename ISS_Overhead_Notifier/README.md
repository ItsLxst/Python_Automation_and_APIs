# 🛰️ ISS Overhead Notifier

This project tracks the International Space Station (ISS) in real-time. If the ISS is currently above your location and it is dark outside (nighttime), the script automatically sends you an email notification so you can go outside and spot it.

### 🛠 Features

- **ISS Tracking:** Uses the Open Notify API to fetch the current GPS coordinates of the ISS.
- **Sun Position Logic:** Uses the Sunrise-Sunset API to determine if it is currently dark at your specific location.
- **Automated Email:** Sends alerts via SMTP (Simple Mail Transfer Protocol) when conditions are met.
- **Continuous Monitoring:** Runs a background loop that checks the position every 60 seconds.

### 🚀 How to Run

1. **Set Environment Variables:**

   Ensure the following keys are set in your system:

   - MY_LAT & MY_LONG (Your coordinates)
   - MY_EMAIL (Your Gmail address)
   - EMAIL_PASSWORD (App-specific password)
   - TO_ADDRESS (Where to send the alert)

2. **Navigate to the Directory:**
   ```bash
   cd ISS_Overhead_Notifier
   ```
3. **Execute the Script:**
    ```bash
    python main.py
    ```