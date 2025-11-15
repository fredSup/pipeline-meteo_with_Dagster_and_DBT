from pathlib import Path
from dagster_dbt import DbtProject

dbt_project = DbtProject(
    project_dir=Path("D:/4DAP/dbt_4DAP"),
    profiles_dir=Path("C:/Users/HP/.dbt")
)
