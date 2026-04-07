import requests
import os
from dotenv import load_dotenv
load_dotenv()

def get_weather():
    # If you want to hardcode them, you assign them directly:
    key = os.getenv("WEATHER_API_KEY", "YOUR_WEATHER_API_KEY")
    city = os.getenv("CITY", "Delhi")

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={key}&units=metric"

    try:
        res = requests.get(url)
        data = res.json()

        # 🔥 DEBUG PRINT
        print("FULL WEATHER DATA:", data)

        # 🔥 SAFE PARSING (no crash)
        if data.get("cod") != 200:
            return {"error": data}

        return {
            "temperature": data.get("main", {}).get("temp"),
            "humidity": data.get("main", {}).get("humidity"),
            "condition": data.get("weather", [{}])[0].get("main")
        }

    except Exception as e:
        return {"error": str(e)}