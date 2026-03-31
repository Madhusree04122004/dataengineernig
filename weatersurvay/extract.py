import requests
import pandas as pd
from config import API_KEY, CITY

def extract_weather_data():

    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}"

    response = requests.get(url)
    data = response.json()

    weather_data = {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "weather": data["weather"][0]["description"]
    }

    df = pd.DataFrame([weather_data])

    return df