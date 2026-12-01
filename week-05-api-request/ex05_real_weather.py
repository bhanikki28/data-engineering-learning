import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": -37.81,       # change to your city
    "longitude": 144.96,
    "current": "temperature_2m,wind_speed_10m",
    "timezone": "auto"
}

try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    current = data["current"]
    units = data["current_units"]

    print(f"Time: {current['time']}")
    print(f"Temperature: {current['temperature_2m']} {units['temperature_2m']}")
    print(f"Wind speed: {current['wind_speed_10m']} {units['wind_speed_10m']}")
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")