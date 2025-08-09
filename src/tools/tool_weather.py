import requests
import os

def get_weather(city: str) -> str:
    """Consulta el clima actual de una ciudad usando OpenWeatherMap."""
    api_key = os.getenv("OPENWEATHER_API_KEY")  # Coloca tu API key en variables de entorno
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&lang=es&units=metric"

    response = requests.get(url)
    data = response.json()

    if response.status_code != 200:
        return f"No pude obtener el clima de {city}."

    temp = data['main']['temp']
    description = data['weather'][0]['description']
    return f"En {city} hay {description} con {temp}°C."
