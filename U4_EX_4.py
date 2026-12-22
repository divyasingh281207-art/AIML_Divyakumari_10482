# Simple probabilistic score model (illustrative, not a real forecast).
def predict_weather(temperature, humidity):
    if humidity >= 75 and temperature <= 28:
        return "Rainy"
    if humidity < 45 and temperature >= 30:
        return "Sunny"
    return "Cloudy"

observations = [(24,82),(34,35),(27,60),(29,78),(32,50)]
for temp, humidity in observations:
    print(f"Temperature={temp}°C, Humidity={humidity}% -> {predict_weather(temp,humidity)}")
