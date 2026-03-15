from api_request import get_weather
import psycopg2
import os


DB_HOST = os.getenv("DB_HOST", "postgres")
DB_PORT = 5432
DB_NAME = os.getenv("DB_NAME", "db")
DB_USER = os.getenv("DB_USER", "user")
DB_PASS = os.getenv("DB_PASSWORD", "pass")

# Debug: Print connection parameters
print(f"Connecting to DB_HOST: {DB_HOST}")
print(f"DB_NAME: {DB_NAME}, DB_USER: {DB_USER}")

def insert_weather(data):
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
    print("Données insérées avec succès !")


if __name__ == "__main__":
# def insert():
    data = get_weather("London")
    print(data)
    insert_weather(data)


# insert()