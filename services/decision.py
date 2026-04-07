def make_decision(sensor, weather):
    advice = []

    # Soil moisture
    if sensor.get("moisture", 0) < 30:
        advice.append("Soil is dry → Irrigate crops")

    # Temperature
    if weather.get("temperature", 0) > 35:
        advice.append("High temperature → Provide cooling or irrigation")

    # Humidity
    if weather.get("humidity", 0) > 80:
        advice.append("High humidity → Risk of fungal disease")

    # Default
    if not advice:
        advice.append("All conditions are optimal")

    return advice