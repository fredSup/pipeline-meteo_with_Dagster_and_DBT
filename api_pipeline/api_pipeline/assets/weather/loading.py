from dagster import asset, AssetExecutionContext
import json
from datetime import datetime
from api_pipeline.partitions.monthly import city_partitions

@asset(
    deps=["raw_weather_data"],
    required_resource_keys={"snowflake"},
    partitions_def=city_partitions,
)
def save_weather_to_snowflake(context: AssetExecutionContext, raw_weather_data):
    city = context.partition_key

    try:
        # 2. Connexion à Snowflake
        with context.resources.snowflake.cursor() as cursor:
            # 3. Création de la table si elle n'existe pas (stockage brut)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS staging_raw_weather (
                    city VARCHAR,
                    raw_json VARIANT,
                    loaded_at TIMESTAMP_NTZ
                )
            """)

            # 4. Insertion du JSON brut
            cursor.execute(
                """
                INSERT INTO staging_raw_weather (city, raw_json, loaded_at)
                SELECT %s, PARSE_JSON(%s), %s
                """,
                (city, json.dumps(raw_weather_data), datetime.utcnow())
            )

        context.log.info(f"Données brutes stockées dans Snowflake pour {city}")

    except Exception as e:
        context.log.error(f"Erreur pendant le chargement ELT : {str(e)}")
        raise