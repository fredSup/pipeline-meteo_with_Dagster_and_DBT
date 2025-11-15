with daily as (
  select * from {{ ref('mart_weather_daily') }}
),

heat_wave as (
  select
    city,
    date_obs,
    temperature_moyenne,
    case
      when temperature_moyenne > 30 then 'Heat Wave'
      else 'Normal'
    end as heat_wave_status
  from daily
)

select * from heat_wave
