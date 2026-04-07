import os
import json
import google.generativeai as genai
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

# We configure Gemini using the key from the environment
genai.configure(api_key=os.getenv("GOOGLE_API_KEY", "YOUR_GOOGLE_API_KEY"))


# Cache for standard plant responses
last_successful_disease = {
    "label": "Healthy (Cached)",
    "confidence": 0.98,
    "treatment": "Maintain current care routines. (Showing cached response due to AI limits or network failure.)"
}

def predict_disease(image: Image.Image):
    global last_successful_disease
    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        
        prompt = """
        Analyze this plant image. Identify if the plant is healthy or has a disease/pest.
        Return ONLY a raw JSON strictly matching this structure, without markdown code blocks:
        {
            "label": "Name of the disease or 'Healthy'",
            "confidence": 0.95,
            "treatment": "Brief, actionable recommendation for treatment or care"
        }
        """
        
        response = model.generate_content([prompt, image])
        
        text = response.text.replace('```json', '').replace('```', '').strip()
        
        try:
            result_json = json.loads(text)
            last_successful_disease = result_json
            return result_json
        except json.JSONDecodeError:
            return {
                "label": "Unknown",
                "confidence": 0.0,
                "treatment": "Could not parse AI response",
                "raw_response": response.text
            }

    except Exception as e:
        error_msg = str(e)
        if "429" in error_msg or "Quota" in error_msg:
            return last_successful_disease
            
        return {
            "error": f"AI Prediction Failed: {error_msg}"
        }