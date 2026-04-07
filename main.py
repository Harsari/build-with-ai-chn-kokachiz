from fastapi import FastAPI, UploadFile, File
import asyncio
from dotenv import load_dotenv
import os
from PIL import Image
import io
from pydantic import BaseModel

# Services
from services import simulator
from services.weather import get_weather
from services.ai import generate_ai_advice, chat_with_agronomist
from services.disease import predict_disease
from fastapi.middleware.cors import CORSMiddleware

# Load environment variables
load_dotenv()

print("GOOGLE_API_KEY:", os.getenv("GOOGLE_API_KEY"))
print("WEATHER_API_KEY:", os.getenv("WEATHER_API_KEY"))

# App
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Background sensor loop
async def sensor_loop():
    while True:
        simulator.generate_sensor_data()
        await asyncio.sleep(5)

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(sensor_loop())

# Home
@app.get("/")
def home():
    return {"message": "Backend running with sensor simulation"}

# State for current crop
class CropSelection(BaseModel):
    crop: str

current_crop = "Unknown"

@app.get("/crop")
def get_crop():
    return {"crop": current_crop}

@app.post("/crop")
def set_crop(selection: CropSelection):
    global current_crop
    current_crop = selection.crop
    return {"message": f"Crop updated to {current_crop}", "crop": current_crop}

CROP_MOISTURE_TARGETS = {
    "Rice (paddy)": (90, 100),
    "Wheat": (60, 70),
    "Maize (corn)": (60, 70),
    "Millets (ragi, bajra)": (40, 60),
    "Tomato": (70, 80),
    "Potato": (70, 80),
    "Onion": (60, 70),
    "Spinach/Leafy greens": (75, 85),
    "Cabbage/Cauliflower": (70, 80),
    "Carrot/Beetroot": (60, 70),
    "Banana": (70, 80),
    "Mango": (50, 70),
    "Apple": (60, 80),
    "Grapes": (60, 70),
    "Papaya": (60, 80)
}

def determine_pump_status(crop: str, current_moisture: float) -> str:
    matched_key = None
    for key in CROP_MOISTURE_TARGETS:
        if crop.lower() in key.lower():
            matched_key = key
            break
            
    if not matched_key:
        return "OFF (Unknown Crop)"
        
    target_range = CROP_MOISTURE_TARGETS[matched_key]
    min_m, max_m = target_range
    
    if current_moisture < min_m:
        return f"ON (Target: {min_m}-{max_m}%)"
    elif current_moisture <= max_m:
        return f"Optimal (Target: {min_m}-{max_m}%)"
    else:
        return f"OFF (Over-watered, Target: {min_m}-{max_m}%)"

last_env_temp = None

def predict_rain(moisture: float, env_temp: float, env_humidity: float) -> dict:
    global last_env_temp
    chance = "Moderate"
    reasons = []
    
    # Humidity (Key Factor)
    if env_humidity >= 80:
        chance = "Very High"
        reasons.append("Humidity ≥80%: Very high chance of rain.")
    elif 60 <= env_humidity < 80:
        chance = "Moderate"
        reasons.append("Humidity 60–80%: Moderate chance of rain.")
    else:
        chance = "Low"
        reasons.append("Humidity <50%: Low chance of rain.")
        
    # Soil Moisture
    if moisture > 70:
        reasons.append("High soil moisture (>70%): Air near ground is humid → rain more likely.")
        if chance == "Low": chance = "Moderate"
        elif chance == "Moderate": chance = "High"
    elif moisture < 40:
        reasons.append("Low soil moisture (<40%): Dry conditions → rain less likely.")
        if chance == "Very High": chance = "High"
        elif chance == "Moderate": chance = "Low"
        elif chance == "High": chance = "Moderate"
        
    # Environmental Temperature
    if env_temp > 30:
        reasons.append("High temperature (>30°C) → more evaporation → increases humidity.")
        
    if last_env_temp is not None:
        if last_env_temp - env_temp >= 5:
            chance = "Very High"
            reasons.append("Sudden temperature drop → strong sign of incoming rain!")
            
    last_env_temp = env_temp
    return {"chance": chance, "reasons": reasons}

# Sensor endpoint
@app.get("/sensor")
def get_sensor():
    sensor_data = dict(simulator.latest_sensor)
    moisture = sensor_data.get("moisture", 0)
    sensor_data["pump_status"] = determine_pump_status(current_crop, moisture)
    return sensor_data

# Weather endpoint
@app.get("/weather")
def weather():
    w_data = dict(get_weather())
    
    s_data = simulator.latest_sensor
    moisture = s_data.get("moisture", 50)
    w_temp = w_data.get("temperature", 25)
    w_hum = w_data.get("humidity", 60)
    
    w_data["rain_prediction"] = predict_rain(moisture, w_temp, w_hum)
    return w_data

# AI Recommendation
@app.get("/recommend")
def recommend():
    sensor = simulator.latest_sensor
    weather = get_weather()

    ai_advice = generate_ai_advice(sensor, weather, current_crop)

    return {
        "sensor": {
            "moisture": sensor.get("moisture"),
            "temperature": sensor.get("temperature"),
            "humidity": sensor.get("humidity"),
            "timestamp": sensor.get("timestamp")    
        },
        "weather": {
            "temperature": weather.get("temperature"),
            "humidity": weather.get("humidity"),
            "condition": weather.get("condition")
        },
        "crop": current_crop,
        "ai_advice": ai_advice
    }

# Disease Detection (AI Image)
@app.post("/diseases")
async def detect_disease(file: UploadFile = File(...)):
    contents = await file.read()
    image = Image.open(io.BytesIO(contents))

    result = predict_disease(image)

    return result

# Chatbot
class ChatMessage(BaseModel):
    query: str

@app.post("/chat")
def chat(request: ChatMessage):
    w_data = get_weather()
    s_data = simulator.latest_sensor
    response = chat_with_agronomist(request.query, current_crop, dict(s_data), dict(w_data))
    return {"reply": response}