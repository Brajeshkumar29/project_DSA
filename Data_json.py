import requests
import json

url = "https://jsonplaceholder.typicode.com/users?utm_source=chatgpt.com"

response = requests.get(url)

data = response.json()

with open("data.json", "w") as file:
    json.dump(data, file, indent=4)

print("Data successfully fetched and saved!")