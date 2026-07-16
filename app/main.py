from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/weather/{city}")
def get_weather(city):

    geocode_url = (
        f"https://geocoding-api.open-meteo.com/v1/search"
        f"?name={city}&count=1")

    location_response = requests.get(geocode_url, timeout=5)
    location_data = location_response.json()

    latitude = location_data["results"][0]["latitude"]
    longitude = location_data["results"][0]["longitude"]


    weather_url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        f"&current_weather=true"
    )

    weather_response = requests.get(weather_url)

    weather_data = weather_response.json()


    return {
        "city": city,
        "latitude": latitude,
        "longitude": longitude,
        "weather": weather_data["current_weather"]
    }

