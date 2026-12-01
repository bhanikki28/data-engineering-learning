import requests

API_URL = "https://jsonplaceholder.typicode.com/todos"
QUERY_PARAMS = {'userId': 3}
response = requests.get(API_URL,params=QUERY_PARAMS)
data = response.json()
print(f"The response url :{response.url}")
print(f"Total no of todos:{len(data)}")
titles = [todo["title"] for todo in data]
for title in titles:
    print(title)