from dagster import sensor, RunRequest, SkipReason
from api_pipeline.jobs.weather_job import weather_pipeline_job
from api_pipeline.resources.get_last_stored_weather_data import get_last_stored_weather_data
from api_pipeline.resources.fetch_weather_data_for_city import fetch_weather_data_for_city
from api_pipeline.partitions.monthly import city_partitions


@sensor(job=weather_pipeline_job, minimum_interval_seconds=300)
def paris_weather_update_sensor(context):
    city = "Paris"  # la partition ciblée

    db_data = get_last_stored_weather_data(city)
    api_data = fetch_weather_data_for_city(city)

    if api_data != db_data:
        context.log.info(f"Changement détecté pour {city}. Déclenchement du job.")

        return RunRequest(
            run_key=f"{city}-update",
            run_config={
                "ops": {
                    "raw_weather_data": {
                        "config": {
                            "city": city
                        }
                    }
                }
            },
            tags={
                "dagster/partition": city  # 👈 Indique la partition utilisée
            }
        )

    return SkipReason(f"Aucun changement détecté pour {city}.")
