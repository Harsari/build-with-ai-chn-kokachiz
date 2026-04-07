import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

# Looks for GOOGLE_API_KEY, otherwise falls back to your literal API key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY", "YOUR_GOOGLE_API_KEY"))

# updated model name to one explicitly supported on your account
model = genai.GenerativeModel("gemini-2.5-flash")

# Cache to hold the last successful AI advice
last_successful_advice = "The crop seems healthy in current weather. Maintain regular watering schedule."

def generate_ai_advice(sensor, weather, crop="Unknown"):
    global last_successful_advice
    try:
        prompt = f"""
        Crop: {crop}
        Sensor Data: {sensor}
        Weather Data: {weather}
        Give short farming advice specific to the selected crop and data.
        """

        response = model.generate_content(prompt)
        last_successful_advice = response.text
        return response.text

    except Exception as e:
        error_msg = str(e)
        if "429" in error_msg or "Quota" in error_msg:
            # Return cached response so the demo doesn't break
            return last_successful_advice + "\n\n*(Note: Showing cached advice due to AI rate limits)*"
        
        return f"AI Error: {error_msg}"

def chat_with_agronomist(query: str, crop: str = "Unknown", sensor: dict = None, weather: dict = None) -> str:
    try:
        prompt = f"""
        You are an AI farming assistant. Help users with crop advice, weather insights, irrigation, soil conditions, and market decisions. Keep answers simple and practical.
        
        Current Farm Context:
        - Crop: {crop}
        - Sensor Data: {sensor}
        - Weather Data: {weather}

        User Message: "{query}"
        """
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        error_msg = str(e)
        if "429" in error_msg or "Quota" in error_msg:
            return "Hello! I am currently experiencing high network traffic (API rate limit). Please try asking your question again in a minute!"
        return f"I'm sorry, I encountered an internal error: {error_msg}"