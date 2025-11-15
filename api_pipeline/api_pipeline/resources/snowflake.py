from dagster import resource
import snowflake.connector
import os
from dotenv import load_dotenv

load_dotenv()

@resource
def snowflake_resource(_):
    """
    Configure la connexion à Snowflake via des variables d'environnement.
    """
    return snowflake.connector.connect(
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_SCHEMA")
    )
