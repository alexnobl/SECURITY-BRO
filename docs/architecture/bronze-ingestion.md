# Bronze Layer — Ingestion Contract

## Objective

Ingest CICIoT2023 CSV files into a persistent Bronze data layer using Apache Spark while preserving the original feature values and source traceability.

## Input

- Dataset: CICIoT2023
- Source format: CSV
- Expected files: 309
- Source feature columns: 39
- Source location: `data/raw/ciciot2023/files/CSV/`

## Output

- Format: Parquet
- Destination: `data/bronze/ciciot2023/`
- Processing engine: Apache Spark
- Partitioning: `attack_type`

## Metadata Columns

| Column | Description |
|---|---|
| `attack_type` | Normalized attack category derived from the source directory |
| `label` | Binary label: 0 = Benign, 1 = Attack |
| `source_label` | Original source category label |
| `source_file` | Original CSV file path |

## Ingestion Rules

1. Read source CSV files using a consistent schema.
2. Preserve all 39 original feature columns.
3. Keep original feature values as strings in Bronze.
4. Derive `attack_type` from the source directory.
5. Normalize `Benign_Final` to `Benign`.
6. Generate binary labels from `attack_type`.
7. Preserve original source category information in `source_label`.
8. Preserve source file information for traceability.
9. Write the resulting dataset in partitioned Parquet format.

## Data Handling

- No feature cleaning in Bronze.
- No numeric type conversion in Bronze.
- No feature engineering in Bronze.
- No duplicate removal in Bronze.
- Validate schema, record counts, labels and metadata after ingestion.

## Validation Results

| Validation | Result |
|---|---:|
| CSV files ingested | 309 |
| Total records | 46,776,700 |
| Attack categories including benign | 34 |
| Benign records | 1,098,191 |
| Attack records | 45,678,509 |
| Invalid binary labels | 0 |
| Null source file values | 0 |
| Null label values | 0 |

## Downstream Layers

- **Silver:** Numeric conversion, cleaning, validation, deduplication and feature preparation.
- **Gold:** Attack-category analytics and aggregated datasets.
- **Machine Learning:** Prepared Silver features are used by the Spark MLlib classification pipeline.

## Storage

Bronze data is stored separately from the original CSV files. Original source data is preserved under the raw dataset directory and is not modified by the ingestion process.
