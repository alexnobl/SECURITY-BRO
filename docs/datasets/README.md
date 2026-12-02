
# SECURITYBRO — Dataset Documentation

## 1. CICIoT2023 (Primary Dataset)

### Source
https://www.unb.ca/cic/datasets/iotdataset-2023.html

### Description
A cybersecurity dataset containing network traffic from an IoT environment with 105 devices and 33 attacks.

### Attack Categories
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
- Primary ETL dataset.
- Distributed Spark transformations.
- Data quality validation.
- Binary intrusion detection.
- Multiclass attack classification.
- Spark performance benchmarking.

### Acquisition Strategy
Download the official CSV distribution only.
Preserve original files in data/raw/ciciot2023/.

### Citation
Neto et al. (2023).
CICIoT2023: A Real-Time Dataset and Benchmark
for Large-Scale Attacks in IoT Environment.

## 2. UNSW-NB15 (Secondary Dataset)

### Source
https://research.unsw.edu.au/projects/unsw-nb15-dataset

### Description
A network intrusion detection dataset containing
2,540,044 records and 49 features with class labels.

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
- UNSW-NB15_1.csv
- UNSW-NB15_2.csv
- UNSW-NB15_3.csv
- UNSW-NB15_4.csv
- UNSW-NB15_features.csv
- UNSW-NB15_GT.csv
- UNSW-NB15_LIST_EVENTS.csv
- UNSW_NB15_training-set.csv
- UNSW_NB15_testing-set.csv

### SECURITYBRO Usage
- Independent data ingestion.
- Source-specific schema handling.
- Feature mapping.
- Independent model evaluation.
- Cross-dataset generalization experiments.

### Acquisition Strategy
Download the full CSV distribution and feature descriptions.
Preserve original files in data/raw/unsw_nb15/.

### Usage Conditions
Free use for academic research is permitted.
Commercial use requires agreement with the authors.
Follow the official citation requirements.

### Citation
Moustafa, N., and Slay, J. (2015).
UNSW-NB15: A comprehensive data set for
network intrusion detection systems.

## 3. Data Integrity Requirements

- Preserve original datasets.
- Never modify original labels.
- Record download dates.
- Record file names and checksums.
- Document dataset provenance.
- Exclude raw datasets from Git.
- Validate schemas before transformations.
- Document preprocessing decisions.

## 4. Acquisition Status

| Dataset | Status |
|---|---|
| CICIoT2023 | Pending |
| UNSW-NB15 | Pending |

## 5. Schema Exploration Status

| Dataset | Schema inspection |
|---|---|
| CICIoT2023 | Pending |
| UNSW-NB15 | Pending |
