-- models/mart/mart_weather_daily.sql

with base as (
    select 
        city,
        date_obs,
        temperature,
        humidite
    from {{ ref('stg_extraction') }}
    where temperature is not null  
      and humidite is not null
),

aggregated as (
    select
        city,
        date_obs,
        round(avg(temperature), 2) as temperature_moyenne,
        round(avg(humidite), 2) as humidite_moyenne
    from base
    group by city, date_obs
)

select * from aggregated
