from dagster_dbt import dbt_assets, DbtCliResource
from api_pipeline.project import dbt_project  
from dagster import SourceAsset, AssetKey


@dbt_assets(manifest=dbt_project.manifest_path)
def dbt_analytics(context, dbt: DbtCliResource):
    yield from dbt.cli(["run"], context=context).stream()
