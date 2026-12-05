# SECURITYBRO — Development Progress

## Current Position

- **Current Phase:** 5 — ML Integration, Reliability and Testing
- **Current Step:** Step 4/4 — End-to-End Validation and Documentation
- Phase 1: Completed
- Phase 2: Completed
- Phase 3: Completed and merged into `main`
- Phase 4: Completed and merged into `main`
- Phase 5: Implementation and targeted inference tests completed; final validation and merge pending
- Next Phase: 6 — Finalization and Presentation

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
- Pipeline execution duration tracking.
- Exception logging with traceback information.
- Context-managed pipeline execution.
- Automatic failure reporting and exception propagation.

Integrated observability into:
- Bronze ingestion.
- Silver transformations.
- Gold analytics.

Verification:
- Standalone JSON logging test passed.
- Python compilation passed.
- Pipeline lifecycle logging verified.

#### Step 6 — Benchmarking and Documentation

Created `scripts/benchmark_silver.py`.

Compared original and compacted Silver datasets using a group-by aggregation workload.

**Benchmark Results**

| Metric | Original Silver | Compacted Silver |
|---|---:|---:|
| Parquet files | 106 | 34 |
| Storage | 773.48 MB | 770.07 MB |
| Records | 46,776,700 | 46,776,700 |
| Categories | 34 | 34 |
| Execution time | 7.92 sec | 1.77 sec |

- Reduced file count by approximately 68%.
- Observed execution time reduction of approximately 77.7%.
- Compacted dataset was approximately 4.47x faster in this benchmark.
- Verified record and category count consistency.

*Benchmark results represent a single measured run and are workload- and environment-dependent.*

**Phase 3 Status:** Completed and merged into `main`.

### Phase 4 — Machine Learning with Spark MLlib

#### Step 1 — ML Dataset Preparation

Created `src/securitybro/ml/dataset.py`.

Implemented:
- Loading Silver Parquet data.
- Separating metadata from the 39 numerical input features.
- Casting features and labels to numeric types.
- Binary label validation.
- Handling null, NaN and infinite feature values.
- Preparing model-ready Spark DataFrames.

#### Step 2 — MLlib Classification Pipeline

Created `src/securitybro/ml/pipeline.py`.

Implemented a reusable Spark MLlib pipeline containing:

1. Median imputation.
2. Vector assembly.
3. Standard scaling.
4. Logistic Regression.

Additional implementation:
- Inverse-frequency class weighting.
- Binary classification validation.
- Configurable Logistic Regression training.

#### Step 3 — Model Training and Evaluation

Created `scripts/train_threat_detector.py`.

Implemented:
- Stratified development sampling.
- Reproducible 80/20 train-test split.
- Class-weighted Logistic Regression training.
- Binary classification evaluation.
- Confusion matrix generation.
- Attack-specific precision, recall and F1 calculation.

**Training Dataset**

| Metric | Value |
|---|---:|
| Training records | 161,351 |
| Testing records | 40,235 |
| Input features | 39 |

**Model Evaluation**

| Metric | Result |
|---|---:|
| ROC-AUC | 0.9935 |
| PR-AUC | 0.9950 |
| Attack precision | 0.9994 |
| Attack recall | 0.9754 |
| Attack F1 | 0.9872 |

**Confusion Matrix**

| Actual | Predicted benign | Predicted attack |
|---|---:|---:|
| Benign | 22,057 | 11 |
| Attack | 447 | 17,720 |

#### Step 4 — Model Persistence and Finalization

- Saved the trained Spark MLlib pipeline model.
- Model location: `models/threat_detector/logistic_regression`
- Verified that the model artifact contains `metadata` and `stages` directories.
- Added model artifacts to Git ignore rules.
- Confirmed that the saved model can be loaded for inference.

**Phase 4 Status:** Completed and merged into `main`.

### Phase 5 — ML Integration, Reliability and Testing

#### Step 1 — Model Inference Foundation

Created `src/securitybro/ml/inference.py`.

Implemented:
- Loading the saved Spark MLlib pipeline.
- Extracting original feature columns from the fitted ImputerModel.
- Validating incoming feature columns.
- Normalizing null, NaN and infinite values.
- Generating predictions using the fitted pipeline.

Created `scripts/run_threat_detection.py`.

Implemented:
- Shared Spark session integration.
- Structured pipeline logging.
- Loading the persisted model.
- Reading Silver Parquet data.
- Running inference on a 20-record sample.
- Displaying attack category, prediction and probability.

**Inference Smoke Test:** Passed.

#### Step 2 — Holdout Evaluation

Created `scripts/evaluate_threat_detector.py`.

Implemented:
- Reproducing the deterministic stratified sample.
- Recreating the original 80/20 split.
- Keeping ground-truth labels separate from inference inputs.
- Evaluating predictions on the holdout partition.
- Generating a confusion matrix.
- Calculating ROC-AUC, PR-AUC, accuracy, attack precision, recall and F1.

**Holdout Evaluation Results**

| Metric | Result |
|---|---:|
| Evaluated records | 40,235 |
| ROC-AUC | 0.9935 |
| PR-AUC | 0.9949 |
| Accuracy | 98.86% |
| Attack precision | 0.9994 |
| Attack recall | 0.9754 |
| Attack F1 | 0.9872 |
| False positives | 11 |
| False negatives | 447 |

The holdout evaluation reproduced the original model evaluation results.

#### Step 3 — Automated Inference Tests

Created `tests/test_ml_inference.py`.

Implemented automated tests for:

- Extracting original input feature columns.
- Normalizing null, NaN and infinite values.
- Rejecting missing required features.
- Generating valid binary predictions.

Used a small synthetic Spark MLlib pipeline to avoid loading the complete CICIoT2023 dataset or retraining the production model during unit tests.

**Test Results**

- 4 tests passed.
- All inference test cases passed.
- Initial test-fixture schema inference issue resolved using an explicit Spark schema.

#### Step 4 — End-to-End Validation and Documentation

Completed:
- Model loading verification.
- Inference smoke testing.
- Holdout evaluation.
- Automated inference testing.

Pending:
- Full project test suite.
- Final Python compilation and Git checks.
- Progress documentation update and commit.
- Pull request review and merge into `main`.

**Phase 5 Status:** Implementation completed; final validation and merge pending.

## Dataset Summary

**CICIoT2023**

| Metric | Value |
|---|---:|
| CSV files | 309 |
| Attack categories | 33 |
| Total categories including benign | 34 |
| Total records | 46,776,700 |
| Benign records | 1,098,191 |
| Attack records | 45,678,509 |
| Input features | 39 |

The dataset is highly imbalanced, with approximately 97.65% attack records and 2.35% benign records.

## Upcoming Work

### Phase 6 — Finalization and Presentation

- Final project integration and validation.
- Documentation and architecture review.
- Update README with project workflow and results.
- Document setup and execution instructions.
- Prepare final project results and GitHub presentation.
- Finalize project release.

## Engineering Practices

Throughout the project:

- Feature-based Git branches.
- Conventional commit messages.
- Pull requests and merging into `main`.
- Centralized configuration.
- Reusable Spark session management.
- Structured logging and error handling.
- Parquet-based data storage.
- Reproducible ML training and evaluation.
- Automated testing.
- Performance benchmarking.
