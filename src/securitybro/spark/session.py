
import os
from pathlib import Path

from pyspark.sql import SparkSession


def create_spark_session(
    app_name: str = "SECURITYBRO",
    master: str = "local[2]",
) -> SparkSession:
    """Create a reusable Spark session for SECURITYBRO."""

    spark_local_dir = Path(
        os.getenv("SECURITYBRO_SPARK_LOCAL_DIR", ".spark-tmp")
    ).expanduser().resolve()

    spark_local_dir.mkdir(parents=True, exist_ok=True)

    spark = (
        SparkSession.builder
        .appName(app_name)
        .master(master)
        .config("spark.driver.memory", "2g")
        .config("spark.driver.host", "127.0.0.1")
        .config("spark.driver.bindAddress", "127.0.0.1")
        .config("spark.default.parallelism", "4")
        .config("spark.sql.shuffle.partitions", "8")
        .config("spark.sql.adaptive.enabled", "true")
        .config("spark.sql.adaptive.coalescePartitions.enabled", "true")
        .config("spark.hadoop.fs.defaultFS", "file:///")
        .config("spark.local.dir", str(spark_local_dir))
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")
    return spark
