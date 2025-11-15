from dagster import build_schedule_from_partitioned_job
from api_pipeline.jobs.weather_job import weather_pipeline_job

weather_daily_schedule = build_schedule_from_partitioned_job(
    job=weather_pipeline_job,
    cron_schedule="30 21 * * *",  
    execution_timezone="Europe/Paris",
    name="weather_daily_schedule"
)












