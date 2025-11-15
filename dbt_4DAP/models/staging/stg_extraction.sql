with source as (
  select *
  from {{ source('raw', 'STAGING_RAW_WEATHER') }}
),

flattened as (
  select
    city,
    f.value::string as date_obs,
    raw_json:hourly.temperature_2m[ f.index ]::float as temperature,
    raw_json:hourly.relative_humidity_2m[ f.index ]::float as humidite,
    loaded_at
  from source,
  lateral flatten(input => raw_json:hourly.time) as f
)

select * from flattened
