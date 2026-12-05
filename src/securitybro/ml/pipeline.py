
from pyspark.ml import Pipeline
from pyspark.ml.feature import Imputer, VectorAssembler, StandardScaler
from pyspark.ml.classification import LogisticRegression
from pyspark.sql import DataFrame
from pyspark.sql import functions as F


def add_class_weights(train_df: DataFrame) -> DataFrame:
    """Apply inverse-frequency weights to binary classes."""

    counts = {
        int(row["label"]): row["count"]
        for row in train_df.groupBy("label").count().collect()
    }

    if set(counts) != {0, 1}:
        raise ValueError(f"Training data must contain both classes: {counts}")

    total = sum(counts.values())

    benign_weight = total / (2.0 * counts[0])
    attack_weight = total / (2.0 * counts[1])

    return train_df.withColumn(
        "class_weight",
        F.when(F.col("label") == 0.0, F.lit(benign_weight))
        .otherwise(F.lit(attack_weight))
    )


def build_classification_pipeline(feature_columns: list[str]) -> Pipeline:
    """Build the baseline Spark MLlib classification pipeline."""

    imputed_columns = [f"{column}_imputed" for column in feature_columns]

    imputer = Imputer(
        strategy="median",
        missingValue=float("nan"),
        inputCols=feature_columns,
        outputCols=imputed_columns,
    )

    assembler = VectorAssembler(
        inputCols=imputed_columns,
        outputCol="raw_features",
        handleInvalid="error",
    )

    scaler = StandardScaler(
        inputCol="raw_features",
        outputCol="features",
        withMean=False,
        withStd=True,
    )

    classifier = LogisticRegression(
        featuresCol="features",
        labelCol="label",
        weightCol="class_weight",
        maxIter=50,
        regParam=0.01,
    )

    return Pipeline(stages=[
        imputer,
        assembler,
        scaler,
        classifier,
    ])


def train_model(
    train_df: DataFrame,
    feature_columns: list[str],
):
    """Fit the classification pipeline."""

    weighted_train = add_class_weights(train_df)

    pipeline = build_classification_pipeline(feature_columns)
    model = pipeline.fit(weighted_train)

    return model
