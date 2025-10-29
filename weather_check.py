import requests
import json

url = 'https://api.openweathermap.org/data/2.5/weather?q=Denver&appid=5bd51a04888208a4cdc431672508e02d&units=metric'

response = requests.get(url)

print("Headers:", dict(response.headers))
print("Status:", response.status_code)
print("JSON Response:")
print(json.dumps(response.json(), indent=2))
