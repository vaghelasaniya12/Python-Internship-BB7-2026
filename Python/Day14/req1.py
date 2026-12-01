
import requests

url = "https://jsonplaceholder.typicode.com/todos"

response = requests.get(url)

if response.status_code == 200:
    todos = response.json()

    for todo in todos[:5]:
        print("ID:", todo["id"])
        print("Title:", todo["title"])
        print("Completed:", todo["completed"])
        print("--------------------")

else:
    print("Failed to fetch todos")
