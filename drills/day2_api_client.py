import requests
url = "https://jsonplaceholder.typicode.com/todos/1"
response = requests.get(url)
print("Status code: ", response.status_code)
data = response.json()
print("API Response: ", data)
print("TODO Title :", data["title"])    