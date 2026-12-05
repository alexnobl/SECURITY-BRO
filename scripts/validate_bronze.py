
from pyspark.sql import functions as F

from securitybro.spark.session import create_spark_session
from securitybro.config import settings


def main():
    spark = create_spark_session("SECURITYBRO-Bronze-Validation")

    try:
        path = str(settings.BRONZE_DIR)
        df = spark.read.parquet(path)

        print("=== BRONZE DATASET VALIDATION ===")
        print("Columns:", len(df.columns))

        checks = df.agg(
            F.count("*").alias("total_records"),
            F.countDistinct("attack_type").alias("categories"),
            F.sum(F.when(F.col("label") == 0, 1).otherwise(0)).alias("benign"),
            F.sum(F.when(F.col("label") == 1, 1).otherwise(0)).alias("attack"),
            F.sum(
                F.when(
                    ((F.col("source_label") == "Benign_Final") &
                     (F.col("label") != 0)) |
                    ((F.col("source_label") != "Benign_Final") &
                     (F.col("label") != 1)),
                    1
                ).otherwise(0)
            ).alias("invalid_labels"),
            F.sum(F.when(F.col("source_file").isNull(), 1).otherwise(0))
             .alias("null_source_files"),
            F.sum(F.when(F.col("source_label").isNull(), 1).otherwise(0))
             .alias("null_source_labels"),
        ).first()

        for key, value in checks.asDict().items():
            print(f"{key}: {value}")

        print("\n=== VALIDATION EXPECTATIONS ===")
        print("Expected records: 46776700")
        print("Expected categories: 34")
        print("Expected benign: 1098191")
        print("Expected attack: 45678509")
        print("Expected invalid labels: 0")
        print("Expected null source files: 0")
        print("Expected null source labels: 0")

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
