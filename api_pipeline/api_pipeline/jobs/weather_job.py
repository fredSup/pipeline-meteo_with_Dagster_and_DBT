from dagster import define_asset_job
from api_pipeline.partitions.monthly import city_partitions


# Création d'un job qui inclut les deux assets
weather_pipeline_job = define_asset_job(
    name="weather_pipeline_job",
    partitions_def=city_partitions  # utilisation des mêmes partitions
)


