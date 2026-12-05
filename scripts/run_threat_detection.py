
from securitybro.spark.session import create_spark_session
from securitybro.config import settings
from securitybro.observability import configure_logging, pipeline_run
from securitybro.ml.inference import (
    DEFAULT_MODEL_PATH,
    get_feature_columns,
    load_threat_detector,
    predict,
)


def main():
    configure_logging()
    spark = None

    try:
        with pipeline_run("threat_detection_inference"):
            spark = create_spark_session(
                "SECURITYBRO-Threat-Detection"
            )

            print("Loading trained threat detection model...")
            model = load_threat_detector(DEFAULT_MODEL_PATH)

            print("Reading Silver dataset...")
            df = spark.read.parquet(str(settings.SILVER_DIR))

            feature_columns = get_feature_columns(model)

            print(f"Model expects {len(feature_columns)} features.")

            # Select a small sample without using the actual label.
            sample = df.select(
                *feature_columns,
                "attack_type",
            ).limit(20)

            print("Generating threat predictions...")
            predictions = predict(model, sample)

            print("\nPrediction results:")
            predictions.select(
                "attack_type",
                "prediction",
                "probability",
            ).show(20, truncate=False)

            print("Inference completed successfully.")

    finally:
        if spark is not None:
            spark.stop()


if __name__ == "__main__":
    main()
