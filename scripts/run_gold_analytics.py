
from pathlib import Path

from securitybro.spark.session import create_spark_session
from securitybro.transformations.gold import build_attack_summary
from securitybro.config import settings


def main():
    spark = create_spark_session("SECURITYBRO-Gold-Analytics")

    try:
        silver_path = settings.SILVER_DIR
        gold_path = settings.GOLD_ATTACK_SUMMARY_DIR

        if gold_path.exists():
            raise FileExistsError(
                f"Gold output already exists: {gold_path}"
            )

        print("Reading Silver dataset...")
        df = spark.read.parquet(silver_path)

        print("Building attack-category summary...")
        summary = build_attack_summary(df)

        print("Writing Gold analytics...")
        (
            summary.write
            .format("parquet")
            .mode("errorifexists")
            .save(str(gold_path))
        )

        print("\nGold analytics completed.")
        print("Output:", gold_path)

        print("\nAttack category summary:")
        spark.read.parquet(str(gold_path)).show(
            50, truncate=False
        )

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
