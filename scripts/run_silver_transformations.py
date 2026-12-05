
from pathlib import Path

from securitybro.spark.session import create_spark_session
from securitybro.transformations.silver import transform_to_silver


def main():
    spark = create_spark_session("SECURITYBRO-Silver-Transformations")

    try:
        bronze_path = "data/bronze/ciciot2023"
        silver_path = Path("data/silver/ciciot2023")

        if silver_path.exists():
            raise FileExistsError(
                f"Silver output already exists: {silver_path}"
            )

        print("Reading Bronze dataset...")
        bronze_df = spark.read.parquet(bronze_path)

        print("Applying Silver transformations...")
        silver_df = transform_to_silver(bronze_df)

        print("Writing Silver Parquet dataset...")

        (
            silver_df.write
            .format("parquet")
            .mode("errorifexists")
            .partitionBy("attack_type")
            .save(str(silver_path))
        )

        print("\nSilver transformations completed.")
        print("Output:", silver_path)

        print("\nSilver schema:")
        silver_df.printSchema()

        print("\nSample records:")
        spark.read.parquet(str(silver_path)).limit(5).show(
            truncate=False
        )

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
