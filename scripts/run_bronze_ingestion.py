
from securitybro.ingestion.ciciot2023 import read_ciciot2023
from securitybro.storage.bronze import write_bronze
from securitybro.config import settings
from securitybro.spark.session import create_spark_session
from securitybro.observability import configure_logging, pipeline_run


def main():
    configure_logging()
    
    spark = create_spark_session("SECURITYBRO-Bronze-Ingestion")

    try:
        with pipeline_run("bronze_ingestion"):
            source = settings.DATA_DIR / "raw" / "ciciot2023" / "files" / "CSV"
            destination = settings.BRONZE_DIR

            print("Reading CICIoT2023 dataset...")

            df = read_ciciot2023(spark, str(source))

            print("Writing Bronze Parquet dataset...")

            write_bronze(df, str(destination))

            print("Bronze ingestion completed.")
            print("Output:", destination)

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
