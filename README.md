# Weather API
(Student Project)
Used Python and FastAPI for builging a simple REST API.
The project accepts HTTP request with a city name, then finds the coordinates using a geocoding service and retrieves current weather from an external weather API.

## Purpose
This project was created to practice:
- REST API 
- FastAPI
- HTTP requests
- JSON data
- communication between APIs

## Technologies
- Python
- FastAPI
- Uvicorn
- Requests
- Open-Meteo API

## Architecture
Client
     ↓
HTTP GET request
     ↓
FastAPI Application
     ↓
Requests coordinates
     ↓
Geocoding API
     ↓
Requests weather data
     ↓
Weather API
     ↓
JSON Response


## How it works

Example request:
http://127.0.0.1:8000/weather/Kyoto

Example response:
{
  "city": "Kyoto",
  "latitude": 35.02107,
  "longitude": 135.75385,
  "weather": {
    "time": "2026-07-15T19:15",
    "interval": 900,
    "temperature": 24.9,
    "windspeed": 3.2,
    "winddirection": 117,
    "is_day": 0,
    "weathercode": 1
  }
}