with daily as (
  select * from {{ ref('mart_weather_daily') }}
),

monthly as (
  select
    city,
    date_trunc('month', cast(date_obs as date)) as mois,
    round(avg(temperature_moyenne), 2) as temperature_moyenne_mensuelle,
    round(avg(humidite_moyenne), 2) as humidite_moyenne_mensuelle
  from daily
  group by 1, 2
)

select * from monthly
