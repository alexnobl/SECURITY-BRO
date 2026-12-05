
from securitybro.spark.session import create_spark_session
from securitybro.transformations.gold import build_attack_summary
from securitybro.config import settings
from securitybro.observability import configure_logging, pipeline_run


def main():
    configure_logging()
    spark = None

    try:
        with pipeline_run("gold_analytics"):
            spark = create_spark_session("SECURITYBRO-Gold-Analytics")

            silver_path = settings.SILVER_DIR
            gold_path = settings.GOLD_ATTACK_SUMMARY_DIR

            if gold_path.exists():
                raise FileExistsError(
                    f"Gold output already exists: {gold_path}"
                )

            print("Reading Silver dataset...")
            df = spark.read.parquet(str(silver_path))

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
        if spark is not None:
            spark.stop()


if __name__ == "__main__":
    main()
