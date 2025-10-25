import psycopg2
from datetime import datetime

import requests

response = requests.get(
    'https://api.openweathermap.org/data/2.5/weather?q=Denver&appid={os.gentenv("WEATHER_API_KEY")}'
)
data = response.json()


