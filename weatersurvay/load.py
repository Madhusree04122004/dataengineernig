import psycopg2
from config import DB_CONFIG

def load_data(df):

    conn = psycopg2.connect(
        database=DB_CONFIG["database"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        host=DB_CONFIG["host"],
        port=DB_CONFIG["port"]
    )

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS weather (
        city TEXT,
        temperature FLOAT,
        humidity INT,
        weather TEXT
    )
    """)

    cursor.execute("""
    INSERT INTO weather (city, temperature, humidity, weather)
    VALUES (%s, %s, %s, %s)
    """, (
        str(df['city'][0]),
        float(df['temperature'][0]),
        int(df['humidity'][0]),
        str(df['weather'][0])
    ))

    conn.commit()
    conn.close()