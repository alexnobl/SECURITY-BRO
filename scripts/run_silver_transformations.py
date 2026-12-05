
from securitybro.spark.session import create_spark_session
from securitybro.transformations.silver import transform_to_silver
from securitybro.config import settings
from securitybro.observability import configure_logging, pipeline_run


def main():
    configure_logging()

    with pipeline_run("silver_transformations"):
        spark = create_spark_session("SECURITYBRO-Silver-Transformations")

        try:
            bronze_path = str(settings.BRONZE_DIR)
            silver_path = settings.SILVER_DIR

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
