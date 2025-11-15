from dagster_dbt import DbtCliResource
from api_pipeline.project import dbt_project 

# Création de la ressource dbt
dbt_resource = DbtCliResource(
    project_dir=dbt_project.project_dir,     
    profiles_dir=dbt_project.profiles_dir     
)
