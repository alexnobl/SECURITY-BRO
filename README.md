# SECURITYBRO

**Cybersecurity Data Engineering and Machine Learning Platform**

An end-to-end cybersecurity analytics pipeline built with Apache Spark and Spark MLlib to process large-scale network traffic data, perform distributed ETL, and detect malicious network activity.

## Overview

SECURITYBRO processes the CICIoT2023 cybersecurity dataset containing approximately 46.7 million network traffic records across 34 categories.

The platform implements a Bronze-Silver-Gold data architecture, optimizes Parquet storage, and uses a machine learning pipeline to classify network traffic as benign or attack.

The project demonstrates distributed data engineering, Spark performance optimization, machine learning, model inference, and automated testing.

## Key Features

- Distributed ingestion of large-scale CSV datasets using PySpark.
- Bronze-Silver-Gold ETL architecture.
- Data cleaning, validation, and feature preparation.
- Partitioned Parquet storage and file compaction.
- Centralized Spark and pipeline configuration.
- Structured JSON logging and error handling.
- Spark MLlib classification pipeline.
- Class-weighted Logistic Regression.
- Persisted model loading and inference.
- Holdout evaluation and automated tests.
- Reproducible Git-based development workflow.

## Technology Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Data Processing | Apache Spark, PySpark, Spark SQL |
| Machine Learning | Spark MLlib |
| Storage | Parquet |
| Dataset | CICIoT2023 |
| Testing | Pytest |
| Runtime | Java 17 |
| Version Control | Git, GitHub |

## Dataset

**Primary dataset:** CICIoT2023

The dataset contains network traffic records representing benign activity and different IoT attack categories.

| Dataset Metric | Value |
|---|---:|
| CSV files | 309 |
| Total categories | 34 |
| Attack categories | 33 |
| Total records | 46,776,700 |
| Benign records | 1,098,191 |
| Attack records | 45,678,509 |
| Numerical input features | 39 |

The dataset is highly imbalanced, with approximately 97.65% attack records and 2.35% benign records.

Dataset source: [CICIoT2023 — Canadian Institute for Cybersecurity](https://www.unb.ca/cic/datasets/iotdataset-2023.html)

The dataset is not included in this repository. It must be acquired separately.

## Architecture

SECURITYBRO follows a Bronze-Silver-Gold data architecture integrated with a Spark MLlib machine learning workflow.

```text
                 CICIoT2023 Dataset
                         |
                         v
                 CSV Data Ingestion
                         |
                         v
                +------------------+
                |   Bronze Layer   |
                | Raw ingested data|
                +------------------+
                         |
                         v
                +------------------+
                |   Silver Layer   |
                | Cleaning and     |
                | feature prep     |
                +------------------+
                         |
                         v
                +------------------+
                |    Gold Layer    |
                | Attack analytics |
                +------------------+

                 Silver Dataset
                         |
                         v
                ML Dataset Preparation
                         |
                         v
                Spark MLlib Pipeline
                         |
                         v
                 Logistic Regression
                         |
                         v
                Persisted ML Model
                         |
                         v
                  Threat Inference
                         |
                         v
                Prediction and Evaluation
```

### Data Layers

**Bronze**
- Ingests raw CICIoT2023 CSV records.
- Adds source metadata and attack labels.
- Stores data in partitioned Parquet format.

**Silver**
- Performs numeric type conversion.
- Handles invalid and missing values.
- Prepares cleaned data for analytics and machine learning.
- Uses attack-category-based partitioning.

**Gold**
- Generates attack-category summaries.
- Calculates record counts and category distributions.
- Stores analytical outputs in Parquet format.

### Machine Learning Workflow

The classification pipeline consists of:

1. Median imputation.
2. Vector assembly.
3. Standard scaling.
4. Class-weighted Logistic Regression.

The trained pipeline is persisted and reused for inference without retraining.

## Performance Optimization

Silver Parquet compaction reduced the number of files while preserving the complete dataset.

| Metric | Original | Compacted |
|---|---:|---:|
| Parquet files | 106 | 34 |
| Storage | 773.48 MB | 770.07 MB |
| Records | 46,776,700 | 46,776,700 |
| Categories | 34 | 34 |
| Benchmark execution | 7.92 sec | 1.77 sec |

Observed benchmark improvement: approximately 77.7% lower execution time, or 4.47x faster for the tested aggregation workload.

*Results represent a single benchmark run and may vary with workload and execution environment.*

## Machine Learning Results

The Logistic Regression model was evaluated on a deterministic stratified holdout sample.

| Metric | Result |
|---|---:|
| ROC-AUC | 0.9935 |
| PR-AUC | 0.9949 |
| Accuracy | 98.86% |
| Attack Precision | 99.94% |
| Attack Recall | 97.54% |
| Attack F1 | 98.72% |

### Confusion Matrix

| Actual Class | Predicted Benign | Predicted Attack |
|---|---:|---:|
| Benign | 22,057 | 11 |
| Attack | 447 | 17,720 |

The model demonstrates strong attack detection performance on the sampled holdout data.

**Evaluation limitation:** The holdout was generated from the same dataset and sampling strategy used during development. These results do not establish generalization to independent network environments or real-time traffic.

## Project Structure

```text
SECURITYBRO/
├── data/
│   ├── bronze/
│   ├── silver/
│   └── gold/
├── docs/
│   ├── architecture/
│   └── PROGRESS.md
├── models/
│   └── threat_detector/
├── scripts/
│   ├── run_bronze_ingestion.py
│   ├── run_silver_transformations.py
│   ├── run_gold_analytics.py
│   ├── compact_silver.py
│   ├── benchmark_silver.py
│   ├── train_threat_detector.py
│   ├── run_threat_detection.py
│   └── evaluate_threat_detector.py
├── src/
│   └── securitybro/
│       ├── ingestion/
│       ├── transformations/
│       ├── storage/
│       ├── spark/
│       ├── ml/
│       ├── config.py
│       └── observability.py
├── tests/
├── pyproject.toml
└── README.md
```

Generated datasets, trained model artifacts, and local temporary files are not committed to Git.

## Setup

### Prerequisites

- Python 3.14
- Java 17
- Apache Spark 4.3.0
- Git

### Clone the repository

```bash
git clone https://github.com/alexnobl/SECURITY-BRO.git

cd SECURITYBRO
```

### Create a virtual environment

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### Install dependencies

Install the project dependencies according to `pyproject.toml`.

### Configure the dataset

Acquire CICIoT2023 separately and place the extracted CSV files in the dataset location expected by the ingestion configuration.

Refer to the project configuration and dataset documentation before running the pipeline.

## Execution

Activate the virtual environment before running commands.

### Run ETL

```bash
python scripts/run_bronze_ingestion.py

python scripts/run_silver_transformations.py

python scripts/run_gold_analytics.py
```

### Compact Silver data

```bash
python scripts/compact_silver.py
```

### Benchmark Silver data

```bash
python scripts/benchmark_silver.py
```

### Train the threat detection model

```bash
python scripts/train_threat_detector.py
```

### Run inference

```bash
python scripts/run_threat_detection.py
```

### Evaluate the model

```bash
python scripts/evaluate_threat_detector.py
```

### Run automated tests

```bash
pytest -q
```

## Configuration

Project paths and Spark settings are centralized in `src/securitybro/config.py`.

| Environment Variable | Default |
|---|---|
| `SECURITYBRO_DATA_DIR` | `data` |
| `SECURITYBRO_SPARK_LOCAL_DIR` | `.spark-tmp` |
| `SECURITYBRO_SPARK_DRIVER_MEMORY` | `2g` |
| `SECURITYBRO_SPARK_PARALLELISM` | `4` |
| `SECURITYBRO_SPARK_SHUFFLE_PARTITIONS` | `8` |

These variables allow the local execution environment to be configured without modifying application code.

## Project Status

| Phase | Description | Status |
|---|---|---|
| 1 | Project Planning and Foundation | Completed |
| 2 | Data Ingestion and ETL | Completed |
| 3 | Pipeline Engineering and Optimization | Completed |
| 4 | Machine Learning with Spark MLlib | Completed |
| 5 | ML Integration, Reliability and Testing | Completed |
| 6 | Finalization and Presentation | In Progress |

## Limitations and Future Improvements

- Evaluate the model on an independent cybersecurity dataset.
- Investigate false negatives and improve attack recall.
- Expand automated testing across ETL and ML components.
- Explore additional classification algorithms.
- Add model monitoring and experiment tracking.
- Evaluate scalable deployment options.

PostgreSQL, external dataset integration, and production deployment are not currently implemented.

## Disclaimer

SECURITYBRO is an educational and portfolio-oriented cybersecurity analytics project.

It is designed for offline network traffic analysis and machine learning experimentation. It is not an autonomous intrusion prevention system and should not be used as a production security control.
