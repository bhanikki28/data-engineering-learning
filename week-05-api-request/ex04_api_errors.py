import requests

API_URL = "https://jsonplaceholder.typicode.com/todos/1"
TIME_OUT = 10

try:
    response = requests.get(API_URL,timeout=TIME_OUT)
    response.raise_for_status()
    data = response.json()
    print(data["title"])
except requests.exceptions.HTTPError as e:
    print(f"Bad Response : {e}")

