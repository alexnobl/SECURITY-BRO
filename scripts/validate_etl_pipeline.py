
from securitybro.spark.session import create_spark_session
from securitybro.config import settings


def main():
    spark = create_spark_session("SECURITYBRO-ETL-Integration-Test")

    try:
        bronze = spark.read.parquet(str(settings.BRONZE_DIR))
        silver = spark.read.parquet(str(settings.SILVER_DIR))
        gold = spark.read.parquet(str(settings.GOLD_ATTACK_SUMMARY_DIR))

        expected_records = 46_776_700
        expected_categories = 34

        print("=== ETL INTEGRATION VALIDATION ===")

        # Bronze validation
        bronze_count = bronze.count()
        assert bronze_count == expected_records
        assert len(bronze.columns) == 43
        print("Bronze: PASSED")

        # Silver validation
        silver_count = silver.count()
        assert silver_count == expected_records
        assert len(silver.columns) == 43

        for column in silver.columns:
            if column in {
                "attack_type", "source_label", "source_file"
            }:
                continue
            if column == "label":
                assert silver.schema[column].dataType.simpleString() == "int"
            else:
                assert silver.schema[column].dataType.simpleString() == "double"

        print("Silver: PASSED")

        # Gold validation
        gold_count = gold.count()
        assert gold_count == expected_categories
        assert gold.agg({"records": "sum"}).first()[0] == expected_records

        percentage_total = gold.agg(
            {"percentage": "sum"}
        ).first()[0]

        assert abs(percentage_total - 100.0) < 0.01

        print("Gold: PASSED")
        print("Gold categories:", gold_count)
        print("Gold percentage total:", percentage_total)

        print("\nALL ETL INTEGRATION CHECKS PASSED")

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
