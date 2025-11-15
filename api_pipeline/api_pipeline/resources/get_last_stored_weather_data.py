import snowflake.connector
import os
from dotenv import load_dotenv
import json


load_dotenv()

def get_snowflake_connection():
    return snowflake.connector.connect(
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_SCHEMA")
    )



def get_last_stored_weather_data(city):
    conn = get_snowflake_connection() 
    try:
        cursor = conn.cursor()  # Création du curseur
        # Exécution de la requête SQL
        cursor.execute(
            "SELECT raw_json FROM weather_data WHERE city = ? ORDER BY loaded_at DESC LIMIT 1", 
            {"city":city}
        )
        result = cursor.fetchone()  # Récupère le premier résultat
        return result[0] if result else None  # Si un résultat est trouvé, le renvoie, sinon None
    except Exception as e:
        print(f"Erreur lors de la récupération des données de la base de données : {e}")
        return None
    finally:
        cursor.close()  # Ferme le curseur
        conn.close()  # Ferme la connexion
