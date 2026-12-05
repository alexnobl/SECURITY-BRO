
from pyspark.sql import SparkSession

from securitybro.config import settings


def create_spark_session(
    app_name: str = "SECURITYBRO",
    master: str = "local[2]",
) -> SparkSession:
    """Create a reusable Spark session for SECURITYBRO."""

    settings.SPARK_LOCAL_DIR.mkdir(parents=True, exist_ok=True)

    spark = (
        SparkSession.builder
        .appName(app_name)
        .master(master)
        .config("spark.driver.memory", settings.SPARK_DRIVER_MEMORY)
        .config("spark.driver.host", "127.0.0.1")
        .config("spark.driver.bindAddress", "127.0.0.1")
        .config("spark.default.parallelism", str(settings.SPARK_DEFAULT_PARALLELISM))
        .config("spark.sql.shuffle.partitions", str(settings.SPARK_SHUFFLE_PARTITIONS))
        .config("spark.sql.adaptive.enabled", "true")
        .config("spark.sql.adaptive.coalescePartitions.enabled", "true")
        .config("spark.hadoop.fs.defaultFS", "file:///")
        .config("spark.local.dir", str(settings.SPARK_LOCAL_DIR))
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")
    return spark
