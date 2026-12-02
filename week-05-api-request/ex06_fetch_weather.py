import requests
import csv

URL = "https://api.open-meteo.com/v1/forecast"


def fetch_weather(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
        "timezone": "auto",
    }
    response = requests.get(URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    current = data["current"]

    return {
        # build a flat dict with: time, temperature, wind_speed
        "time" : current['time'],
        "temperature": current['temperature_2m'],
        "wind_speed": current['wind_speed_10m']

    }
cities = [
    {"city": "Melbourne", "latitude": -37.81, "longitude": 144.96},
    {"city": "Sydney", "latitude": -33.87, "longitude": 151.21},
    {"city": "Perth", "latitude": -32.87, "longitude": 121.21},
    {"city": "Madurai", "latitude": 9.93, "longitude": 78.12}
]
rows = []
for city in cities:
    weather = fetch_weather(city["latitude"],city["longitude"])
    weather["city"] = city["city"]
    rows.append(weather)

print(rows)

fieldnames = ["city", "time", "temperature", "wind_speed"]

with open("weather.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

try:
    print(fetch_weather(-37.81, 144.96))
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")