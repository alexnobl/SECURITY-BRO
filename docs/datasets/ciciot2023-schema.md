# CICIoT2023 — Validated Schema

## 1. Dataset Validation

| Check | Result |
|---|---:|
| CSV files inspected | 309 |
| Files with matching headers | 309 |
| Files with invalid headers | 0 |
| Feature columns | 39 |
| Benign and attack sample schemas | Identical |

All inspected CSV files contain the same 39 source feature columns.

## 2. Feature Columns

The CICIoT2023 source CSV files contain the following 39 features:

| No. | Feature | No. | Feature |
|---:|---|---:|---|
| 1 | Header_Length | 21 | SSH |
| 2 | Protocol Type | 22 | IRC |
| 3 | Time_To_Live | 23 | TCP |
| 4 | Rate | 24 | UDP |
| 5 | fin_flag_number | 25 | DHCP |
| 6 | syn_flag_number | 26 | ARP |
| 7 | rst_flag_number | 27 | ICMP |
| 8 | psh_flag_number | 28 | IGMP |
| 9 | ack_flag_number | 29 | IPv |
| 10 | ece_flag_number | 30 | LLC |
| 11 | cwr_flag_number | 31 | Tot sum |
| 12 | ack_count | 32 | Min |
| 13 | syn_count | 33 | Max |
| 14 | fin_count | 34 | AVG |
| 15 | rst_count | 35 | Std |
| 16 | HTTP | 36 | Tot size |
| 17 | HTTPS | 37 | IAT |
| 18 | DNS | 38 | Number |
| 19 | Telnet | 39 | Variance |
| 20 | SMTP | | |

## 3. Source Data Types

The initial Spark schema inspection used `inferSchema=False`.

Therefore:
- All 39 source feature columns were initially read as strings.
- Numeric conversion is performed during Silver transformations and ML dataset preparation.
- The ML dataset preparation casts all 39 model input features to double.
- Invalid values, including null, NaN and infinity, are normalized before model processing.

The current Spark MLlib model uses all 39 features as numerical inputs, including `Protocol Type`.

## 4. Label Strategy

Labels are derived from the source directory.

| Source directory | attack_type | label |
|---|---|---:|
| Benign_Final | Benign | 0 |
| Attack directory | Directory name | 1 |

The `attack_type` field retains the individual source attack category for analytics and category-level evaluation.

The current machine learning implementation performs binary classification:

- `0`: Benign
- `1`: Attack

Multiclass attack classification is not currently implemented.

## 5. Dataset Validation Results

### Source Schema Validation

- 309 CSV files inspected.
- All 309 files have matching headers.
- All files contain the same 39 feature columns.

### Bronze Data Validation

| Check | Result |
|---|---:|
| Total records | 46,776,700 |
| Categories including benign | 34 |
| Benign records | 1,098,191 |
| Attack records | 45,678,509 |
| Invalid labels | 0 |
| Null source file values | 0 |
| Null label values | 0 |

### ETL Validation

- Bronze, Silver and Gold ETL validation completed.
- Record counts and category distributions were checked.
- Silver transformations and Parquet outputs were validated.
- Gold attack-category analytics were generated.
- The original and compacted Silver datasets were checked for record and category count consistency.

## 6. Validation Limitations

The validation results establish source-header consistency and the documented ingestion and ETL checks.

They do not establish:
- Independent verification of every source record against the original PCAP traffic.
- Absence of all semantically invalid or misleading feature values.
- Generalization of the trained model to independent network environments.
- Production readiness for real-time intrusion detection.

Further independent dataset evaluation and broader data-quality testing remain potential improvements.
