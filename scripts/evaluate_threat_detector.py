
from pyspark.ml.evaluation import (
    BinaryClassificationEvaluator,
    MulticlassClassificationEvaluator,
)
from pyspark.sql import functions as F

from securitybro.spark.session import create_spark_session
from securitybro.config import settings
from securitybro.observability import configure_logging, pipeline_run
from securitybro.ml.dataset import prepare_dataset
from securitybro.ml.inference import (
    DEFAULT_MODEL_PATH,
    load_threat_detector,
    predict,
)


def main():
    configure_logging()
    spark = None

    try:
        with pipeline_run("threat_detector_evaluation"):
            spark = create_spark_session(
                "SECURITYBRO-Threat-Detector-Evaluation"
            )

            print("Loading trained model...")
            model = load_threat_detector(DEFAULT_MODEL_PATH)

            print("Reading Silver dataset...")
            df = spark.read.parquet(str(settings.SILVER_DIR))

            prepared, _ = prepare_dataset(df)

            print("Recreating the training sample and holdout split...")
            sampled = prepared.sampleBy(
                "label",
                fractions={0.0: 0.10, 1.0: 0.002},
                seed=42,
            )

            _, test_df = sampled.randomSplit(
                [0.8, 0.2],
                seed=42,
            )

            # Keep ground truth separate from inference input.
            test_df = test_df.withColumn(
                "_evaluation_id",
                F.monotonically_increasing_id(),
            )

            ground_truth = test_df.select(
                "_evaluation_id",
                "label",
            )

            inference_input = test_df.drop("label")

            print("Generating predictions on held-out traffic...")
            predictions = predict(model, inference_input)

            evaluated = predictions.join(
                ground_truth,
                on="_evaluation_id",
                how="inner",
            )

            total = evaluated.count()

            if total == 0:
                raise ValueError("Holdout dataset is empty.")

            print(f"\nEvaluated records: {total}")

            print("\nConfusion matrix:")
            (
                evaluated.groupBy("label", "prediction")
                .count()
                .orderBy("label", "prediction")
                .show()
            )

            binary_evaluator = BinaryClassificationEvaluator(
                labelCol="label",
                rawPredictionCol="rawPrediction",
            )

            classification_evaluator = MulticlassClassificationEvaluator(
                labelCol="label",
                predictionCol="prediction",
            )

            print("\nEvaluation metrics:")
            print(
                "ROC-AUC:",
                binary_evaluator.setMetricName(
                    "areaUnderROC"
                ).evaluate(evaluated),
            )
            print(
                "PR-AUC:",
                binary_evaluator.setMetricName(
                    "areaUnderPR"
                ).evaluate(evaluated),
            )
            print(
                "Accuracy:",
                classification_evaluator.setMetricName(
                    "accuracy"
                ).evaluate(evaluated),
            )
            print(
                "Attack Precision:",
                classification_evaluator
                .setMetricName("precisionByLabel")
                .setMetricLabel(1.0)
                .evaluate(evaluated),
            )
            print(
                "Attack Recall:",
                classification_evaluator
                .setMetricName("recallByLabel")
                .setMetricLabel(1.0)
                .evaluate(evaluated),
            )
            print(
                "Attack F1:",
                classification_evaluator
                .setMetricName("fMeasureByLabel")
                .setMetricLabel(1.0)
                .evaluate(evaluated),
            )

            print("\nHoldout evaluation completed.")

    finally:
        if spark is not None:
            spark.stop()


if __name__ == "__main__":
    main()
