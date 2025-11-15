from dagster import Definitions
from .assets.weather.extraction import raw_weather_data
from .assets.weather.loading import save_weather_to_snowflake
from .resources.snowflake import snowflake_resource

defs = Definitions(
    assets=[raw_weather_data, save_weather_to_snowflake],
    resources={
        "snowflake": snowflake_resource
    }
)