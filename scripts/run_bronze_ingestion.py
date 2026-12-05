
from securitybro.spark.session import create_spark_session
from securitybro.ingestion.ciciot2023 import read_ciciot2023
from securitybro.storage.bronze import write_bronze
from securitybro.config import settings


def main():
    spark = create_spark_session("SECURITYBRO-Bronze-Ingestion")

    try:
        source = "data/raw/ciciot2023/files/CSV"
        destination = str(settings.BRONZE_DIR)

        print("Reading CICIoT2023 dataset...")

        df = read_ciciot2023(spark, source)

        print("Writing Bronze Parquet dataset...")

        write_bronze(df, destination)

        print("Bronze ingestion completed.")
        print("Output:", destination)

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
