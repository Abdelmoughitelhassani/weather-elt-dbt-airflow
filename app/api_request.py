import requests
import os 

API_KEY = os.environ.get("WEATHERSTACK_API_KEY")
BASE_URL = "http://api.weatherstack.com/current"

def get_weather(city):
    params = {
        "access_key": API_KEY,
        "query": city,
        "units": "m"  # 'm' pour Celsius, 'f' pour Fahrenheit
    }
    response = requests.get(BASE_URL, params=params)
    data = response.json()
    # print(f"{data} \n")
    if "error" in data:
        print("Erreur :", data["error"]["info"])
        return None
    
    location = data.get("location", {})
    current = data.get("current", {})
    
    air_quality = current.get("air_quality", {})
    
    return {
        "recorded_time": location.get("localtime"),  # '2025-10-18 16:06'
        "city": location.get("name"),
        "temperature": current.get("temperature"),
        "weather_desc": current.get("weather_descriptions", [None])[0],
        "humidity": current.get("humidity"),
        "wind_speed": current.get("wind_speed"),
        "air_quality_co": float(air_quality.get("co", 0)),
        "air_quality_no2": float(air_quality.get("no2", 0)),
        "air_quality_pm2_5": float(air_quality.get("pm2_5", 0))
    }


# Exemple d’appel
if __name__ == "__main__":
    weather = get_weather("Paris")
    print(weather)
