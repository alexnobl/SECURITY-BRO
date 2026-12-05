# SECURITYBRO — Development Progress

## Current Position

- Current Phase: 4 — Machine Learning with Spark MLlib
- Current Step: Step 4/4 — Model Persistence and Finalization
- Phase 1: Completed
- Phase 2: Completed
- Phase 3: Completed and merged into `main`
- Phase 4: Model training and evaluation completed; persistence verification pending
- Next Phase: Phase 5 — ML Integration, Reliability and Testing

## Completed

### Phase 1 — Project Planning and Foundation

- Local development environment inspection
- Python, Java, Git and PySpark verification
- Spark local execution verification
- Project structure and configuration
- Initial documentation and architecture planning
- CICIoT2023 dataset acquisition and exploration
- GitHub repository initialization

### Phase 2 — Data Ingestion & ETL

- Defined Bronze ingestion contract
- Configured reusable Spark session
- Implemented CICIoT2023 reader
- Implemented folder-based attack category and binary label assignment
- Ingested 309 CSV files using Apache Spark
- Generated Bronze Parquet dataset
- Validated Bronze data quality
- Implemented Silver numeric transformations
- Generated Gold attack category analytics
- Completed ETL integration validation

### Phase 3 — Pipeline Engineering & Optimization

#### Step 1 — Spark Execution Analysis

- Inspected Spark runtime configuration.
- Examined physical execution plans using `explain()`.
- Identified aggregation, shuffle and exchange operations.
- Analyzed the global aggregation window in Gold analytics.
- Examined Spark partitioning and execution behavior.

#### Step 2 — Partitioning Strategy

- Examined Silver partitioning by `attack_type`.
- Analyzed Parquet file counts and sizes.
- Identified 34 attack categories and their data distribution.
- Identified significant class imbalance across categories.
- Evaluated the existing Silver file layout.

#### Step 3 — Performance Optimization

**Silver Parquet Compaction**

| Metric | Before | After |
|---|---:|---:|
| Parquet files | 106 | 34 |
| Storage (`du -sh`) | 781M | 777M |
| Records | 46,776,700 | 46,776,700 |
| Categories | 34 | 34 |

- Reduced Parquet file count by approximately 68%.
- Preserved all records and attack categories.
- Created a separate compacted dataset without modifying original Silver data.

**Spark Temporary Storage**

- Configured `spark.local.dir` to use disk-backed storage instead of WSL `/tmp` tmpfs.
- Made the temporary directory configurable through `SECURITYBRO_SPARK_LOCAL_DIR`.
- Used `.spark-tmp` as the default directory.
- Resolved temporary storage capacity issues during compaction.

#### Step 4 — Configurable Pipeline

Created `src/securitybro/config.py`.

Centralized:
- Bronze, Silver and Gold dataset paths.
- Compacted Silver output path.
- Spark temporary storage.
- Spark driver memory.
- Spark default parallelism.
- Spark shuffle partition count.

Implemented environment overrides:

| Environment variable | Default |
|---|---|
| `SECURITYBRO_DATA_DIR` | `data` |
| `SECURITYBRO_SPARK_LOCAL_DIR` | `.spark-tmp` |
| `SECURITYBRO_SPARK_DRIVER_MEMORY` | `2g` |
| `SECURITYBRO_SPARK_PARALLELISM` | `4` |
| `SECURITYBRO_SPARK_SHUFFLE_PARTITIONS` | `8` |

Verification:
- Python compilation passed.
- Configuration path resolution passed.
- Environment override test passed.
- Shared Spark session verification passed.
- ETL scripts integrated with centralized configuration.

#### Step 5 — Logging and Error Handling

Created `src/securitybro/observability.py`.

Implemented:
- Centralized application logging using Python's built-in `logging` module.
- Custom JSON log formatter.
- UTC timestamps and log levels.
- Pipeline lifecycle events.
