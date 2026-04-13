# 🏃 Exercise Tracking to Google Sheets

This project allows you to log your daily workouts into a Google Sheet using natural language. It calculates calories burned based on your activity and duration using the API Ninjas service and automatically saves the data via Sheety.

### 🛠 Features

- **Calorie Calculation:** Uses the API Ninjas Calories Burned API to determine the energy expenditure of specific exercises.
- **Google Sheets Integration:** Automatically appends workout data (date, time, exercise, duration, and calories) to a spreadsheet using Sheety API.
- **Authentication:** Features Basic Auth for secure communication with the Sheety endpoint.
- **User Input:** Dynamic interaction for logging any type of physical activity and its duration.

### 🚀 How to Run

1. **Set Environment Variables:**

   Ensure these keys are configured in your environment:

   - API_KEY (From API Ninjas)
   - SHEETY_END (Your Sheety project endpoint)
   - SHEETY_USERNAME & SHEETY_PASSWORD (For Sheety Basic Auth)

2. **Navigate to the Directory:**

   ```bash
   cd Exercise_Tracking
   ```
3. **Execute the Script:**
    ```bash
    python main.py
    ```
### 📋 Usage Example

**Input:** Which exercise did you do?: Cycling

**Input:** How many minutes did you do it?: 45

**Result:** A new row is added to your Google Sheet with the formatted date, time, and calculated calories.