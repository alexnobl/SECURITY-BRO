
from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

from securitybro.config import settings


METADATA_COLUMNS = {
    "source_file",
    "source_label",
    "attack_type",
    "label",
}

EXPECTED_FEATURE_COUNT = 39
RANDOM_SEED = 42


def load_dataset(spark: SparkSession) -> DataFrame:
    """Load the Silver cybersecurity dataset."""
    return spark.read.parquet(str(settings.SILVER_DIR))



def prepare_dataset(df: DataFrame) -> tuple[DataFrame, list[str]]:
    """Select numeric features and validate binary classification labels."""

    feature_columns = [
        column for column in df.columns
        if column not in METADATA_COLUMNS
    ]

    if len(feature_columns) != EXPECTED_FEATURE_COUNT:
        raise ValueError(
            f"Expected {EXPECTED_FEATURE_COUNT} features, "
            f"found {len(feature_columns)}: {feature_columns}"
        )

    if "label" not in df.columns:
        raise ValueError("Dataset is missing the label column")

    prepared = df.select(
        *[
            F.col(f"`{c}`").cast("double").alias(c)
            for c in feature_columns
        ],
        F.col("label").cast("double").alias("label"),
    )

    # Replace null, NaN and Infinity feature values with null.
    for column in feature_columns:
        feature = F.col(f"`{column}`")

        prepared = prepared.withColumn(
            column,
            F.when(
                feature.isNull()
                | F.isnan(feature)
                | (F.abs(feature) == float("inf")),
                F.lit(None).cast("double"),
            ).otherwise(feature),
        )

    prepared = prepared.filter(F.col("label").isin(0.0, 1.0))

    return prepared, feature_columns



def split_dataset(
    df: DataFrame,
    train_ratio: float = 0.8,
    seed: int = RANDOM_SEED,
) -> tuple[DataFrame, DataFrame]:
    """Create reproducible training and testing datasets."""

    if not 0 < train_ratio < 1:
        raise ValueError("train_ratio must be between 0 and 1")

    return tuple(
        df.randomSplit([train_ratio, 1.0 - train_ratio], seed=seed)
    )
