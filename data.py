import os
from datetime import datetime, timedelta

import matplotlib.pyplot as plt
import pandas as pd
import requests

# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")


def get_weather(lat, long, start_date, en_date):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={long}&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
    response = requests.get(url)
    return response.json()


# Extract the daily data
daily_data = get_weather(12.97, 77.59, start_date, end_date)["daily"]


# Extract the daily data
df = pd.DataFrame(
    {
        "date": daily_data["time"],
        "max_temperature": daily_data["temperature_2m_max"],
        "min_temperature": daily_data["temperature_2m_min"],
    }
)

# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df["date"], df["max_temperature"], marker="o", label="Max Temp")
plt.plot(df["date"], df["min_temperature"], marker="o", label="Min Temp")

# Add labels and title
plt.xlabel("Date")
plt.ylabel("Temperature")
plt.title("Bangalore Temperatre - Last 7 days")
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save the plot
plt.savefig("weather_chart.png")
plt.show()


# Save to CSV
if not os.path.exists("data/bangalore_weather.csv"):
    os.mkdir("data")

df.to_csv("data/bangalore_weather.csv", index=False)
print("Data Saved to data/bangalore_weather.csv")
