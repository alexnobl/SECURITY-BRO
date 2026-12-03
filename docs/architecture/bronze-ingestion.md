
# Bronze Layer — Ingestion Contract

## Objective

Ingest CICIoT2023 CSV files into a persistent Bronze data layer
using Apache Spark.

## Input

- Dataset: CICIoT2023
- Source format: CSV
- Expected files: 309
- Source feature columns: 39
- Source location: data/raw/ciciot2023/files/CSV/

## Output

- Format: Parquet
- Destination: data/bronze/ciciot2023/
- Processing engine: Apache Spark

## Metadata columns

| Column | Description |
|---|---|
| attack_type | Attack name derived from source directory |
| label | 0 = Benign, 1 = Attack |
| source_file | Original CSV file path |
| ingested_at | Timestamp when the record was ingested |

## Ingestion rules

1. Read all source CSV files using a consistent schema.
2. Preserve all 39 original feature columns.
3. Keep original feature values as strings in Bronze.
4. Derive attack_type from the parent directory.
5. Map Benign_Final to Benign.
6. Generate binary labels from attack_type.
7. Preserve source file information for traceability.
8. Write the result in Parquet format.

## Data handling

- No feature cleaning in Bronze.
- No numeric type conversion in Bronze.
- No duplicate removal in Bronze.
- Validate schema and record counts after ingestion.

## Downstream layers

- Silver: cleaning, validation and type conversion.
- Gold: analytical datasets and ML-ready features.
