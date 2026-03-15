{{config(
    materialized='table',
    unique_key='id'
)}}

with source as (
    select * from {{source('public', 'weather_data')}}
),


score as (
    select 
        id, city, temperature, weather_desc as weather_description, 
        humidity, wind_speed, air_quality_co, air_quality_no2, 
        air_quality_pm2_5,

        case
            when air_quality_co <= 1 and air_quality_no2 <= 50 and air_quality_pm2_5 <= 10 then 'Très bonne qualité de l’air'
            when air_quality_co <= 5 and air_quality_no2 <= 100 and air_quality_pm2_5 <= 25 then 'Bonne qualité de l’air'
            when air_quality_co <= 10 and air_quality_no2 <= 200 and air_quality_pm2_5 <= 50 then 'Qualité de l’air modérée'
            when air_quality_co <= 30 and air_quality_no2 <= 400 and air_quality_pm2_5 <= 75 then 'Mauvaise qualité de l’air'
            else 'Très mauvaise qualité de l’air'
        end as air_quality_result,

        cast(recorded_at as date) as date, 
        extract(hour from recorded_at) as hour, 
        extract(minute from recorded_at) as minute, 
        to_char(recorded_at, 'Day') as day      
from source
)


select * from score