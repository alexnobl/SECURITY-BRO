# SECURITYBRO — Dataset Documentation

## 1. CICIoT2023 — Primary Dataset

### Source

https://www.unb.ca/cic/datasets/iotdataset-2023.html

### Description

CICIoT2023 is a cybersecurity dataset containing network traffic from an IoT environment with 105 devices and 33 attacks.

### Attack Categories

The dataset includes attack categories such as:

- DDoS
- DoS
- Recon
- Web-based
- Brute Force
- Spoofing
- Mirai

Benign traffic is also included.

### Dataset Format

- CSV: Extracted network-flow features.
- PCAP: Original captured network traffic.
- Example: ML demonstration notebooks.
- Supplementary material: Collection and processing tools.

### SECURITYBRO Usage

CICIoT2023 is the primary dataset currently integrated into SECURITYBRO.

Implemented uses:

- Distributed Spark data ingestion.
- Bronze-Silver-Gold ETL processing.
- Data quality and schema validation.
- Binary attack classification.
- Attack-category analytics.
- Spark MLlib model training and evaluation.
- Spark performance benchmarking.

Multiclass attack classification and cross-dataset evaluation are not currently implemented.

### Acquisition Strategy

- Download the official CSV distribution.
- Preserve original files in `data/raw/ciciot2023/`.
- Keep raw source data separate from generated ETL outputs.
- Exclude downloaded dataset files from Git.

### Dataset Summary

| Metric | Value |
|---|---:|
| CSV files | 309 |
| Attack categories | 33 |
| Categories including benign | 34 |
| Total records | 46,776,700 |
| Feature columns | 39 |
| Benign records | 1,098,191 |
| Attack records | 45,678,509 |

### Acquisition and Schema Status

| Activity | Status |
|---|---|
| Dataset acquisition | Completed |
| CSV extraction | Completed |
| Schema inspection | Completed |
| Header consistency validation | Completed |
| Spark ingestion | Completed |
| ETL processing | Completed |
| ML integration | Completed |

### Citation

Neto et al. (2023).

*CICIoT2023: A Real-Time Dataset and Benchmark for Large-Scale Attacks in IoT Environment.*

---

## 2. UNSW-NB15 — Secondary Dataset

### Source

https://research.unsw.edu.au/projects/unsw-nb15-dataset

### Description

UNSW-NB15 is a network intrusion detection dataset containing approximately 2,540,044 records and 49 features with class labels.

### Attack Categories

- Fuzzers
- Analysis
- Backdoors
- DoS
- Exploits
- Generic
- Reconnaissance
- Shellcode
- Worms

Benign traffic is also included.

### Dataset Files

- `UNSW-NB15_1.csv`
- `UNSW-NB15_2.csv`
- `UNSW-NB15_3.csv`
- `UNSW-NB15_4.csv`
- `UNSW-NB15_features.csv`
- `UNSW-NB15_GT.csv`
- `UNSW-NB15_LIST_EVENTS.csv`
- `UNSW_NB15_training-set.csv`
- `UNSW_NB15_testing-set.csv`

### Planned SECURITYBRO Usage

- Independent data ingestion.
- Source-specific schema handling.
- Feature mapping.
- Independent model evaluation.
- Cross-dataset generalization experiments.

UNSW-NB15 has not been acquired or integrated into the current pipeline.

### Acquisition Strategy

- Download the official CSV distribution and feature descriptions.
- Preserve original files in `data/raw/unsw_nb15/`.
- Validate the source schema before implementing ingestion.

### Usage Conditions

- Free use for academic research is permitted.
- Commercial use requires agreement with the authors.
- Follow the official citation requirements.

### Citation

Moustafa, N., and Slay, J. (2015).

*UNSW-NB15: A comprehensive data set for network intrusion detection systems.*

---

## 3. Data Integrity Requirements

- Preserve original datasets.
- Keep original source files unchanged.
- Record download dates.
- Record file names and checksums where applicable.
- Document dataset provenance.
- Exclude raw datasets from Git.
- Validate schemas before transformations.
- Document preprocessing decisions.
- Keep generated datasets separate from raw source data.

## 4. Dataset Acquisition Status

| Dataset | Status |
|---|---|
| CICIoT2023 | Acquired |
| UNSW-NB15 | Planned |

## 5. Schema Exploration Status

| Dataset | Schema Inspection |
|---|---|
| CICIoT2023 | Completed |
| UNSW-NB15 | Not started |

## 6. Current Dataset Integration

Only CICIoT2023 is currently integrated into the SECURITYBRO ETL and machine learning workflows.

UNSW-NB15 remains a planned secondary dataset for future independent evaluation and cross-dataset generalization experiments.
