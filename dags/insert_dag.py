from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
import requests
import psycopg2
import os



def get_weather(city):
    API_KEY = "0269d17ce291a15ec862de2b1c8bb2de"
    BASE_URL = "http://api.weatherstack.com/current"
    params = {
        "access_key": API_KEY,
        "query": city,
        "units": "m"  # 'm' pour Celsius, 'f' pour Fahrenheit
    }
    response = requests.get(BASE_URL, params=params)
    data = response.json()
    # print(f"{data} \n")
    if "error" in data:
        print("Erreur :", data["error"]["info"])
        return None
    
    location = data.get("location", {})
    current = data.get("current", {})
    
    air_quality = current.get("air_quality", {})
    
    return {
        "recorded_time": location.get("localtime"),  # '2025-10-18 16:06'
        "city": location.get("name"),
        "temperature": current.get("temperature"),
        "weather_desc": current.get("weather_descriptions", [None])[0],
        "humidity": current.get("humidity"),
        "wind_speed": current.get("wind_speed"),
        "air_quality_co": float(air_quality.get("co", 0)),
        "air_quality_no2": float(air_quality.get("no2", 0)),
        "air_quality_pm2_5": float(air_quality.get("pm2_5", 0))
    }



def insert_weather_to_db(data):
    """Insère les données météo dans la base de données"""
    DB_HOST = os.getenv("DB_HOST", "postgres")
    DB_PORT = 5432
    DB_NAME = os.getenv("DB_NAME", "db")
    DB_USER = os.getenv("DB_USER", "user")
    DB_PASS = os.getenv("DB_PASSWORD", "pass")
    
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO weather_data (
            recorded_time, city, temperature, weather_desc,
            humidity, wind_speed, air_quality_co, air_quality_no2, air_quality_pm2_5
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        data["recorded_time"],
        data["city"],
        data["temperature"],
        data["weather_desc"],
        data["humidity"],
        data["wind_speed"],
        data["air_quality_co"],
        data["air_quality_no2"],
        data["air_quality_pm2_5"]
    ))
    conn.commit()
    cur.close()
    conn.close()
    print(f"Données insérées avec succès pour {data['city']} !")


def insert_weather_data():
    """Fonction principale appelée par Airflow"""
    data = get_weather("London")
    if data:
        print(f"Données récupérées: {data}")
        insert_weather_to_db(data)
    else:
        raise Exception("Impossible de récupérer les données météo")


default_args = {
    'owner': 'abdelmoughit',
    'retries': 5,
    'retry_delay': timedelta(minutes=1)
}


with DAG(
    default_args=default_args,
    dag_id='insert_data_record',
    description='Insert weather data record',
    start_date=datetime(2025, 10, 18),
    catchup=False,
    # schedule='* * * * *'  # Toutes les minutes
    schedule='*/5 * * * *'  # Toutes les 5 minutes au lieu de 1
) as dag:
    
    insert_task = PythonOperator(
        task_id='insert_weather',
        python_callable=insert_weather_data
    )

