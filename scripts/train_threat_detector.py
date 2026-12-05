
from pathlib import Path

from pyspark.ml.evaluation import (
    BinaryClassificationEvaluator,
    MulticlassClassificationEvaluator,
)

from securitybro.ml.dataset import (
    load_dataset,
    prepare_dataset,
    split_dataset,
)
from securitybro.ml.pipeline import train_model
from securitybro.spark.session import create_spark_session


def main():
    spark = create_spark_session("SECURITYBRO-Threat-Detection")

    try:
        print("Loading Silver dataset...")
        raw = load_dataset(spark)
        prepared, feature_columns = prepare_dataset(raw)

        print("Creating stratified development sample...")
        sample = prepared.sampleBy(
            "label",
            fractions={0.0: 0.10, 1.0: 0.002},
            seed=42,
        )

        train_df, test_df = split_dataset(sample)

        print("Training records:", train_df.count())
        print("Testing records:", test_df.count())
        print("Features:", len(feature_columns))

        print("Training Logistic Regression...")
        model = train_model(train_df, feature_columns)

        print("Evaluating model...")
        predictions = model.transform(test_df)

        roc = BinaryClassificationEvaluator(
            labelCol="label",
            metricName="areaUnderROC",
        ).evaluate(predictions)

        pr = BinaryClassificationEvaluator(
            labelCol="label",
            metricName="areaUnderPR",
        ).evaluate(predictions)

        evaluator = MulticlassClassificationEvaluator(
            labelCol="label",
            predictionCol="prediction",
        )

        attack_precision = evaluator.evaluate(
            predictions,
            {evaluator.metricName: "precisionByLabel",
             evaluator.metricLabel: 1.0},
        )

        attack_recall = evaluator.evaluate(
            predictions,
            {evaluator.metricName: "recallByLabel",
             evaluator.metricLabel: 1.0},
        )

        attack_f1 = evaluator.evaluate(
            predictions,
            {evaluator.metricName: "fMeasureByLabel",
             evaluator.metricLabel: 1.0},
        )

        print("\n========== MODEL RESULTS ==========")
        print(f"ROC-AUC:          {roc:.4f}")
        print(f"PR-AUC:           {pr:.4f}")
        print(f"Attack Precision: {attack_precision:.4f}")
        print(f"Attack Recall:    {attack_recall:.4f}")
        print(f"Attack F1:        {attack_f1:.4f}")

        print("\n========== CONFUSION MATRIX ==========")
        predictions.groupBy("label", "prediction").count().orderBy(
            "label", "prediction"
        ).show()

        model_path = Path("models/threat_detector/logistic_regression")
        model_path.parent.mkdir(parents=True, exist_ok=True)

        model.write().overwrite().save(str(model_path))

        print(f"Model saved: {model_path.resolve()}")

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
