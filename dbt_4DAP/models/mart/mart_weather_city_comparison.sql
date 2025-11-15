with base as (
    select *
    from {{ ref('mart_weather_daily') }}
),

comparison as (
    select
        b1.date_obs,
        b1.city as city_1,
        b1.temperature_moyenne as temperature_1,
        b2.city as city_2,
        b2.temperature_moyenne as temperature_2,
        round(b1.temperature_moyenne - b2.temperature_moyenne, 2) as ecart_temperature
    from base b1
    join base b2
        on b1.date_obs = b2.date_obs
        and b1.city < b2.city -- évite les doublons inversés et les auto-jointures
)

select * from comparison
