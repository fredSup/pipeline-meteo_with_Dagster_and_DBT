from dagster import StaticPartitionsDefinition

city_partitions = StaticPartitionsDefinition(partition_keys=["Paris", "Lyon", "Marseille"])
