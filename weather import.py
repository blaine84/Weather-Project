import psycopg2
from datetime import datetime

# conn = psycopg2.connect(
#     dbname="weather_data",
#     user="weather_user",
#     password="Howslunch11",
#     host="localhost",
#     port="5432"
# )

# cur = conn.cursor()

# data = {
#     "city": "Denver",
#     "observation_time": datetime.now(),
#     "temperature_celsius": 22.1,
#     "humidity_percent": 50,
#     "wind_speed_kph": 11.2,
#     "conditions": "Sunny",
# }

# cur.execute("""
#     INSERT INTO weather_observations (
#             city,
#             observation_time,
#             temperature_celsius,
#             humidity_percent,
#             wind_speed_kph,
#             conditions
#             ) VALUES (%s, %s, %s, %s, %s, %s)
#             """,(data["city"],
#                 data["observation_time"],
#                 data["temperature_celsius"],
#                 data["humidity_percent"],
#                 data["wind_speed_kph"],
#                 data["conditions"]
#             ))
# conn.commit()
# cur.close()
# conn.close()
# print("Weather observation data inserted successfully.")

import requests

response = requests.get(
    'https://api.openweathermap.org/data/2.5/weather?q=Denver&appid=5bd51a04888208a4cdc431672508e02d'
)
data = response.json()


