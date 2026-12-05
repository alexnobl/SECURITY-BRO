
from pathlib import Path

from pyspark.ml import PipelineModel
from pyspark.ml.feature import ImputerModel
from pyspark.sql import DataFrame, functions as F


DEFAULT_MODEL_PATH = Path("models/threat_detector/logistic_regression")


def load_threat_detector(
    model_path: str | Path = DEFAULT_MODEL_PATH,
) -> PipelineModel:
    """Load a previously trained Spark MLlib threat detection pipeline."""

    path = Path(model_path)

    if not path.exists():
        raise FileNotFoundError(f"Trained model not found: {path}")

    return PipelineModel.load(str(path))


def get_feature_columns(model: PipelineModel) -> list[str]:
    """Get the original input columns expected by the fitted Imputer."""

    imputer = next(
        (
            stage
            for stage in model.stages
            if isinstance(stage, ImputerModel)
        ),
        None,
    )

    if imputer is None:
        raise ValueError("Model does not contain a fitted ImputerModel.")

    return imputer.getInputCols()


def prepare_inference_data(
    df: DataFrame,
    feature_columns: list[str],
) -> DataFrame:
    """Validate and normalize incoming features before prediction."""

    missing_columns = sorted(set(feature_columns) - set(df.columns))

    if missing_columns:
        raise ValueError(
            f"Input data is missing required features: {missing_columns}"
        )

    for column in feature_columns:
        value = F.col(column).cast("double")

        df = df.withColumn(
            column,
            F.when(
                value.isNull()
                | F.isnan(value)
                | (F.abs(value) == float("inf")),
                F.lit(None).cast("double"),
            ).otherwise(value),
        )

    return df


def predict(
    model: PipelineModel,
    df: DataFrame,
) -> DataFrame:
    """Generate benign/attack predictions for incoming network traffic."""

    feature_columns = get_feature_columns(model)
    prepared_df = prepare_inference_data(df, feature_columns)

    return model.transform(prepared_df)
