import requests

## Retrieve the response and parse through it

todos_response = requests.get("https://jsonplaceholder.typicode.com/todos")

todos_list = todos_response.json()

completed_todos_list = [todo for todo in todos_list if todo["completed"]]
print(f"Total no of todos : {len(todos_list)}")
print(f"Completed Ones : {len(completed_todos_list)}")