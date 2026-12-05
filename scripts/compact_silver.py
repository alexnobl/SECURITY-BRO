from pathlib import Path

from securitybro.spark.session import create_spark_session
from securitybro.config import settings


def main():
    spark = create_spark_session("SECURITYBRO-Silver-Compaction")

    source_path = settings.SILVER_DIR
    output_path = settings.SILVER_COMPACTED_DIR

    try:
        if not source_path.exists():
            raise FileNotFoundError(
                f"Silver dataset not found: {source_path}"
            )

        if output_path.exists():
            raise FileExistsError(
                f"Compacted output already exists: {output_path}"
            )

        print("Reading Silver dataset...")
        df = spark.read.parquet(str(source_path))

        print("Original partitions:", df.rdd.getNumPartitions())

        print("Compacting files by attack_type...")

        compacted = (
            df.repartition(8, "attack_type")
        )

        (
            compacted.write
            .format("parquet")
            .partitionBy("attack_type")
            .mode("errorifexists")
            .save(str(output_path))
        )

        print("Validating compacted dataset...")

        result = spark.read.parquet(str(output_path))

        original_count = df.count()
        compacted_count = result.count()

        original_categories = df.select(
            "attack_type"
        ).distinct().count()

        compacted_categories = result.select(
            "attack_type"
        ).distinct().count()

        print("\n========== VALIDATION ==========")
        print("Original records:", original_count)
        print("Compacted records:", compacted_count)
        print("Original categories:", original_categories)
        print("Compacted categories:", compacted_categories)

        if (
            original_count != compacted_count
            or original_categories != compacted_categories
        ):
            raise ValueError("Compaction validation failed.")

        print("\nSilver compaction completed successfully.")
        print("Output:", output_path)

    finally:
        spark.stop()


if __name__ == "__main__":
    main()