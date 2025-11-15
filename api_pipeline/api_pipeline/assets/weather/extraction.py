import requests
from dagster import asset, job
from api_pipeline.partitions.monthly import city_partitions


CITIES = [
    {"name": "Paris", "lat": 48.8566, "lon": 2.3522},
    {"name": "Lyon", "lat": 45.7640, "lon": 4.8357},
    {"name": "Marseille", "lat": 43.2965, "lon": 5.3698}
]

@asset(partitions_def=city_partitions)
def raw_weather_data(context):
    city_name = context.partition_key
    city = next(c for c in CITIES if c["name"] == city_name)

    try:
        response = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": city["lat"],
                "longitude": city["lon"],
                "hourly": "temperature_2m,relative_humidity_2m",
                "timezone": "Europe/Paris"
            },
            timeout=10
        )
        response.raise_for_status()
        context.log.info(f"Données récupérées pour {city_name}")
        return response.json()
    except Exception as e:
        context.log.error(f"Erreur dans raw_weather_data ({city_name}): {e}")
        raise