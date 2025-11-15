with daily as (
  select * from {{ ref('mart_weather_daily') }}
),

yearly as (
  select
    city,
    extract(year from cast(date_obs as date)) as annee,
    round(avg(temperature_moyenne), 2) as temperature_moyenne_annuelle,
    round(avg(humidite_moyenne), 2) as humidite_moyenne_annuelle
  from daily
  group by 1, 2
)

select * from yearly
