import requests
import psycopg2
from datetime import datetime, timezone

API_KEY = '5bd51a04888208a4cdc431672508e02d'
cities = ['Denver', 
          'Tulum,MX', 
          'San Jose,CR', 
          'Vancouver,CA', 
          'New York,US', 
          'Los Angeles,US', 
          'Miami,US', 
          'Seattle,US', 
          'Chicago,US',
          'Key West,US',
          'Washington DC,US']


conn = psycopg2.connect(
    dbname="postgres",
    user="weather_user",
    password="Howslunch11",
    host="192.168.2.108",
    port="5432"
)
cur = conn.cursor()

for city in cities:
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric'
    response = requests.get(url)
    if response.status_code != 200:
        print(f"Error {response.status_code}: {response.text}")
        continue
    data = response.json()

    try:
        temperature = data['main']['temp']
        feels_like = data['main']['feels_like']
        pressure = data['main']['pressure']
        visibility= data['visibility']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        wind_direction = data['wind']['deg']
        conditions = data['weather'][0]['description']
        observation_time= datetime.fromtimestamp(data['dt'], tz=timezone.utc)
        latitude = data['coord']['lat']
        longitude = data['coord']['lon']
        code = data['cod']
        cloud_cover = data['clouds']['all']
        sunrise = datetime.fromtimestamp(data['sys']['sunrise'], tz=timezone.utc)
        sunset = datetime.fromtimestamp(data['sys']['sunset'], tz=timezone.utc)
        timezone_offset = data['timezone']


        # print(f"City: {city}")
        # print(f"Time: {observation_time}")
        # print(f"Temperature: {temperature}°C")
        # print(f"Humidity: {humidity}%")
        # print(f"Wind Speed: {wind_speed} m/s")
        # print(f"Conditions: {conditions}")


        cur.execute("""
                    INSERT INTO public.weather_observations(
                    city,
                    observation_time,
                    temperature_celsius,
                    humidity_percent,
                    wind_speed_kph,
                    conditions,
                    feels_like_celsius,
                    pressure,
                    visibility,
                    wind_direction,
                    latitude,
                    longitude,
                    code,
                    cloud_cover,
                    sunrise,
                    sunset,
                    timezone_offset                    
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """, (
                    city,
                    observation_time,
                    temperature,
                    humidity,
                    wind_speed * 3.6,
                    conditions,
                    feels_like,
                    pressure,
                    visibility,
                    wind_direction,
                    latitude,
                    longitude,
                    code,
                    cloud_cover,
                    sunrise,
                    sunset,
                    timezone_offset
            ))
    except KeyError as e:
        print(f"Missing data for {city}: {e}")
    except Exception as e:
        print(f"An error occurred for {city}: {e}")
conn.commit()
cur.close()
conn.close()


            


