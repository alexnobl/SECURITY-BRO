from pathlib import Path

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql.functions import (
    col,
    input_file_name,
    lit,
    regexp_extract,
    when,
)
from pyspark.sql.types import (
    StringType,
    StructField,
    StructType,
)


CICIOT_COLUMNS = [
    "Header_Length",
    "Protocol Type",
    "Time_To_Live",
    "Rate",
    "fin_flag_number",
    "syn_flag_number",
    "rst_flag_number",
    "psh_flag_number",
    "ack_flag_number",
    "ece_flag_number",
    "cwr_flag_number",
    "ack_count",
    "syn_count",
    "fin_count",
    "rst_count",
    "HTTP",
    "HTTPS",
    "DNS",
    "Telnet",
    "SMTP",
    "SSH",
    "IRC",
    "TCP",
    "UDP",
    "DHCP",
    "ARP",
    "ICMP",
    "IGMP",
    "IPv",
    "LLC",
    "Tot sum",
    "Min",
    "Max",
    "AVG",
    "Std",
    "Tot size",
    "IAT",
    "Number",
    "Variance",
]


def get_ciciot_schema() -> StructType:
    """Return the validated CICIoT2023 schema."""

    return StructType(
        [
            StructField(column, StringType(), True)
            for column in CICIOT_COLUMNS
        ]
    )


def read_ciciot2023(
    spark: SparkSession,
    data_root: str | Path,
) -> DataFrame:
    """
    Read CICIoT2023 CSV files recursively.

    Feature values remain strings in the raw ingestion stage.
    Labels are derived from the parent directory name.
    """

    data_path = Path(data_root)

    if not data_path.exists():
        raise FileNotFoundError(
            f"CICIoT2023 dataset directory not found: {data_path}"
        )

    raw_df = (
        spark.read
        .format("csv")
        .schema(get_ciciot_schema())
        .option("header", "true")
        .option("recursiveFileLookup", "true")
        .option("pathGlobFilter", "*.csv")
        .option("mode", "PERMISSIVE")
        .option("enforceSchema", "false")
        .load(str(data_path))
    )

    labeled_df = (
        raw_df
        .withColumn("source_file", input_file_name())
        .withColumn(
            "source_label",
            regexp_extract(
                col("source_file"),
                r"/([^/]+)/[^/]+$",
                1,
            ),
        )
        .withColumn(
            "attack_type",
            when(
                col("source_label") == "Benign_Final",
                lit("Benign"),
            ).otherwise(col("source_label")),
        )
        .withColumn(
            "label",
            when(col("source_label") == "Benign_Final", 0)
            .otherwise(1),
        )
    )

    return labeled_df