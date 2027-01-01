"""Job PySpark local: conta registros por fonte. Nao ha cluster."""

from __future__ import annotations

from pyspark.sql import SparkSession


def count_by_source(rows: list[tuple[str, str]]) -> dict[str, int]:
    spark = (
        SparkSession.builder.master("local[1]")
        .appName("prj010-spark")
        .config("spark.ui.enabled", "false")
        .config("spark.sql.shuffle.partitions", "1")
        .getOrCreate()
    )
    try:
        df = spark.createDataFrame(rows, ["source", "record_id"])
        counted = df.groupBy("source").count().collect()
        return {row["source"]: int(row["count"]) for row in counted}
    finally:
        spark.stop()
