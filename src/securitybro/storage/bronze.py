
from pathlib import Path

from pyspark.sql import DataFrame


def write_bronze(
    df: DataFrame,
    output_path: str | Path,
) -> None:
    """Write raw ingested cybersecurity data to partitioned Parquet."""

    output = Path(output_path)

    if output.exists():
        raise FileExistsError(
            f"Bronze output already exists: {output}"
        )

    (
        df.write
        .format("parquet")
        .mode("errorifexists")
        .partitionBy("attack_type")
        .save(str(output))
    )
