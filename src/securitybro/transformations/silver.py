
from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from securitybro.ingestion.ciciot2023 import CICIOT_COLUMNS


def transform_to_silver(df: DataFrame) -> DataFrame:
    """
    Convert raw CICIoT2023 feature columns into numeric types.
    Preserve metadata and all records.
    """

    expressions = []

    for column in df.columns:
        if column in CICIOT_COLUMNS:
            expressions.append(
                F.expr(f"try_cast(`{column}` AS DOUBLE)").alias(column)
            )
        elif column == "label":
            expressions.append(
                F.col("label").cast("integer").alias("label")
            )
        else:
            expressions.append(F.col(f"`{column}`"))

    return df.select(*expressions)
