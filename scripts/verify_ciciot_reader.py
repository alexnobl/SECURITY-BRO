from securitybro.spark.session import create_spark_session
from securitybro.ingestion.ciciot2023 import read_ciciot2023
from securitybro.config import settings


DATA_ROOT = "data/raw/ciciot2023/files/CSV"


def main():
    spark = create_spark_session(
        app_name="SECURITYBRO-CICIoT-Reader"
    )

    try:
        df = read_ciciot2023(spark, DATA_ROOT)

        print("Schema:")
        df.printSchema()

        print("\nSample records:")
        df.select(
            "attack_type",
            "label",
            "source_label",
            "source_file",
        ).show(10, truncate=False)

        print("\nAttack directory distribution:")
        (
            df.groupBy("attack_type", "label")
            .count()
            .orderBy("attack_type")
            .show(50, truncate=False)
        )

        print("\nTotal columns:", len(df.columns))
        print("Reader verification successful.")

    finally:
        spark.stop()


if __name__ == "__main__":
    main()