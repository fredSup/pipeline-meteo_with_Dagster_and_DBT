from turtle import st
from dagster import Definitions, fs_io_manager
import os
from api_pipeline.assets.weather.extraction import raw_weather_data
from api_pipeline.assets.weather.loading import save_weather_to_snowflake
from api_pipeline.jobs.weather_job import weather_pipeline_job
from api_pipeline.schedules.weather_schedule import weather_daily_schedule
from api_pipeline.resources.snowflake import snowflake_resource
from api_pipeline.sensors.weather_sensor import paris_weather_update_sensor
from api_pipeline.resourcedbt import dbt_resource
from api_pipeline.assets.assets_dbt import dbt_analytics



# Définir le chemin d'un répertoire temporaire
storage_dir = "D:/4DAP/api_pipeline/.tmp_dagster_home_edupy9sv/storage"

# S'assurer que le répertoire existe
os.makedirs(storage_dir, exist_ok=True)

all_assets = [raw_weather_data, save_weather_to_snowflake, dbt_analytics]  

# Puis, définir le io_manager
defs = Definitions(
    assets=all_assets,
    jobs=[weather_pipeline_job],
    schedules=[weather_daily_schedule],
    sensors=[paris_weather_update_sensor],
    resources={
        "snowflake": snowflake_resource,
        "dbt": dbt_resource,
        "io_manager": fs_io_manager.configured({"base_dir": storage_dir}),  # Spécifier le répertoire
    }
)
