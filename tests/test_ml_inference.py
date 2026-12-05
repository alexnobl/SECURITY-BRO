
import pytest

from pyspark.ml import Pipeline
from pyspark.ml.classification import LogisticRegression
from pyspark.ml.feature import Imputer, StandardScaler, VectorAssembler
from pyspark.sql.types import DoubleType, StructField, StructType

from securitybro.spark.session import create_spark_session
from securitybro.ml.inference import (
    get_feature_columns,
    predict,
    prepare_inference_data,
)


FEATURES = ["feature_a", "feature_b", "feature_c"]


@pytest.fixture(scope="module")
def spark():
    session = create_spark_session("SECURITYBRO-ML-Tests")
    yield session
    session.stop()


@pytest.fixture(scope="module")
def model(spark):
    training_data = [
        (1.0, 2.0, 3.0, 0.0),
        (2.0, 1.0, 3.0, 0.0),
        (3.0, 2.0, 1.0, 0.0),
        (2.0, 3.0, 2.0, 0.0),
        (8.0, 8.0, 8.0, 1.0),
        (9.0, 7.0, 8.0, 1.0),
        (7.0, 9.0, 8.0, 1.0),
        (8.0, 10.0, 9.0, 1.0),
    ]

    df = spark.createDataFrame(
        training_data,
        FEATURES + ["label"],
    )

    pipeline = Pipeline(stages=[
        Imputer(
            inputCols=FEATURES,
            outputCols=[f"{c}_imputed" for c in FEATURES],
            strategy="median",
        ),
        VectorAssembler(
            inputCols=[f"{c}_imputed" for c in FEATURES],
            outputCol="raw_features",
        ),
        StandardScaler(
            inputCol="raw_features",
            outputCol="features",
            withMean=False,
            withStd=True,
        ),
        LogisticRegression(
            featuresCol="features",
            labelCol="label",
            maxIter=10,
        ),
    ])

    return pipeline.fit(df)


def test_get_feature_columns(model):
    columns = get_feature_columns(model)

    assert columns == FEATURES



def test_prepare_inference_data_normalizes_invalid_values(spark):
    schema = StructType([
        StructField("feature_a", DoubleType(), True),
        StructField("feature_b", DoubleType(), True),
        StructField("feature_c", DoubleType(), True),
    ])

    df = spark.createDataFrame(
        [
            (None, float("nan"), float("inf")),
        ],
        schema,
    )

    prepared = prepare_inference_data(df, FEATURES)
    result = prepared.first()

    assert result["feature_a"] is None
    assert result["feature_b"] is None
    assert result["feature_c"] is None



def test_prepare_inference_data_rejects_missing_features(spark):
    df = spark.createDataFrame(
        [(1.0, 2.0)],
        ["feature_a", "feature_b"],
    )

    with pytest.raises(ValueError, match="missing required features"):
        prepare_inference_data(df, FEATURES)


def test_predict_returns_binary_predictions(spark, model):
    df = spark.createDataFrame(
        [
            (None, float("nan"), float("inf")),
            (8.0, 8.0, 8.0),
        ],
        FEATURES,
    )

    predictions = predict(model, df)

    results = predictions.select(
        "prediction",
        "probability",
    ).collect()

    assert len(results) == 2

    for result in results:
        assert result["prediction"] in (0.0, 1.0)
        assert result["probability"] is not None
