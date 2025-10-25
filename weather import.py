import psycopg2
from datetime import datetime

import requests

response = requests.get(
    'https://api.openweathermap.org/data/2.5/weather?q=Denver&appid=5bd51a04888208a4cdc431672508e02d'
)
data = response.json()


