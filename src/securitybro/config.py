
import os
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def env_path(name: str, default: str) -> Path:
    """Resolve a path from an environment variable or project default."""
    value = Path(os.getenv(name, default)).expanduser()
    return (PROJECT_ROOT / value).resolve() if not value.is_absolute() else value.resolve()


class Settings:
    DATA_DIR = env_path("SECURITYBRO_DATA_DIR", "data")

    BRONZE_DIR = DATA_DIR / "bronze" / "ciciot2023"
    SILVER_DIR = DATA_DIR / "silver" / "ciciot2023"
    SILVER_COMPACTED_DIR = DATA_DIR / "silver" / "ciciot2023_compacted"
    GOLD_DIR = DATA_DIR / "gold" / "ciciot2023"
    GOLD_ATTACK_SUMMARY_DIR = GOLD_DIR / "attack_summary"

    SPARK_LOCAL_DIR = env_path("SECURITYBRO_SPARK_LOCAL_DIR", ".spark-tmp")
    SPARK_DRIVER_MEMORY = os.getenv("SECURITYBRO_SPARK_DRIVER_MEMORY", "2g")
    SPARK_DEFAULT_PARALLELISM = int(
        os.getenv("SECURITYBRO_SPARK_PARALLELISM", "4")
    )
    SPARK_SHUFFLE_PARTITIONS = int(
        os.getenv("SECURITYBRO_SPARK_SHUFFLE_PARTITIONS", "8")
    )


settings = Settings()
