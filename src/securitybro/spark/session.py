
import os

from pyspark.sql import SparkSession


def create_spark_session(
    app_name: str = "SECURITYBRO",
    master: str = "local[2]",
) -> SparkSession:
    """
    Create a reusable Spark session for SECURITYBRO.
    """

    # Windows hostname compatibility
    os.environ["SPARK_LOCAL_HOSTNAME"] = "localhost"
    os.environ["SPARK_LOCAL_IP"] = "127.0.0.1"

    spark = (
        SparkSession.builder
        .appName(app_name)
        .master(master)

        # Driver configuration
        .config("spark.driver.memory", "2g")
        .config("spark.driver.host", "127.0.0.1")
        .config("spark.driver.bindAddress", "127.0.0.1")

        # Execution configuration
        .config("spark.default.parallelism", "4")
        .config("spark.sql.shuffle.partitions", "8")

        # Query optimization
        .config("spark.sql.adaptive.enabled", "true")
        .config(
            "spark.sql.adaptive.coalescePartitions.enabled",
            "true",
        )

        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")

    return spark
