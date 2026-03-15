CREATE TABLE IF NOT EXISTS weather_data (
    id SERIAL PRIMARY KEY,
    recorded_time TIMESTAMP,
    city VARCHAR(50),
    temperature FLOAT,
    weather_desc VARCHAR(50),
    humidity INT,
    wind_speed FLOAT,
    air_quality_co FLOAT,
    air_quality_no2 FLOAT,
    air_quality_pm2_5 FLOAT,
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


CREATE USER airflow WITH PASSWORD 'airflow';
CREATE DATABASE airflow OWNER airflow;