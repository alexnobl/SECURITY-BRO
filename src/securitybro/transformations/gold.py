
from pyspark.sql import DataFrame
from pyspark.sql import functions as F
from pyspark.sql.window import Window


def build_attack_summary(df: DataFrame) -> DataFrame:
    """Build attack-category distribution analytics."""

    summary = (
        df.groupBy("attack_type", "label")
        .agg(F.count("*").alias("records"))
    )

    total_window = Window.partitionBy()

    return (
        summary
        .withColumn(
            "total_records",
            F.sum("records").over(total_window)
        )
        .withColumn(
            "percentage",
            F.round(
                F.col("records") * 100 / F.col("total_records"),
                4
            )
        )
        .orderBy(F.desc("records"))
    )
