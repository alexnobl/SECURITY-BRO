
import time
from pathlib import Path

from securitybro.config import settings
from securitybro.spark.session import create_spark_session


def benchmark(spark, name: str, path: Path):
    print(f"\nBenchmarking: {name}")

    files = list(path.rglob("*.parquet"))
    size_mb = sum(f.stat().st_size for f in files) / (1024 * 1024)

    start = time.perf_counter()

    result = (
        spark.read.parquet(str(path))
        .groupBy("attack_type")
        .count()
        .collect()
    )

    duration = time.perf_counter() - start
    counts = {row["attack_type"]: row["count"] for row in result}

    print(f"Files: {len(files)}")
    print(f"Size: {size_mb:.2f} MB")
    print(f"Categories: {len(counts)}")
    print(f"Records: {sum(counts.values())}")
    print(f"Execution time: {duration:.2f} seconds")

    return counts, duration


def main():
    spark = create_spark_session("SECURITYBRO-Silver-Benchmark")

    try:
        original, original_time = benchmark(
            spark, "Original Silver", settings.SILVER_DIR
        )
        compacted, compacted_time = benchmark(
            spark, "Compacted Silver", settings.SILVER_COMPACTED_DIR
        )

        if original != compacted:
            raise ValueError("Benchmark validation failed: category counts differ")

        print("\n========== BENCHMARK SUMMARY ==========")
        print("Data validation: PASSED")
        print(f"Original time: {original_time:.2f}s")
        print(f"Compacted time: {compacted_time:.2f}s")
        print(
            f"Time difference: "
            f"{original_time - compacted_time:.2f}s"
        )

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
