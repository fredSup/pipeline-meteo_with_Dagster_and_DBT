import requests

def fetch_weather_data_for_city(city):
    lat_lon = {
        "Paris": {"latitude": 48.8566, "longitude": 2.3522},
        # Ajoute d'autres villes ici si besoin
    }
    coords = lat_lon[city]

    response = requests.get(
        f"https://api.open-meteo.com/v1/forecast?latitude={coords['latitude']}&longitude={coords['longitude']}&hourly=temperature_2m"
    )
    return response.json()  # ✅ Important de convertir en dict ici


