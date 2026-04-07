import random
from datetime import datetime

latest_sensor = {}

def generate_sensor_data():
    global latest_sensor   # 🔥 REQUIRED

    latest_sensor = {
        "moisture": random.randint(30, 70),
        "temperature": random.randint(20, 40),
        "humidity": random.randint(30, 70),
        "timestamp": datetime.now().isoformat()
    }
    
    print("Sensor data generated:", latest_sensor)