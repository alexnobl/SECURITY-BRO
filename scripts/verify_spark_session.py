
from securitybro.spark.session import create_spark_session
from securitybro.config import settings


def main():
    spark = create_spark_session(
        app_name="SECURITYBRO-Verification"
    )

    try:
        print("Spark version:", spark.version)
        print("Application:", spark.sparkContext.appName)
        print("Master:", spark.sparkContext.master)

        print(
            "Shuffle partitions:",
            spark.conf.get("spark.sql.shuffle.partitions"),
        )

        print(
            "Adaptive execution:",
            spark.conf.get("spark.sql.adaptive.enabled"),
        )

        print("\nTesting DataFrame execution:")

        df = spark.range(1, 6)
        df.show()

        print("Spark session verification successful.")

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
