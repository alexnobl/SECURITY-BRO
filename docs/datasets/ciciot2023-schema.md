
# CICIoT2023 — Validated Schema

## Dataset validation

| Check | Result |
|---|---:|
| CSV files inspected | 309 |
| Files with matching headers | 309 |
| Files with invalid headers | 0 |
| Feature columns | 39 |
| Benign and attack sample schemas | Identical |

## Feature columns

All source CSVs contain these 39 columns:

- Header_Length
- Protocol Type
- Time_To_Live
- Rate
- fin_flag_number, syn_flag_number, rst_flag_number
- psh_flag_number, ack_flag_number, ece_flag_number, cwr_flag_number
- ack_count, syn_count, fin_count, rst_count
- HTTP, HTTPS, DNS, Telnet, SMTP, SSH, IRC
- TCP, UDP, DHCP, ARP, ICMP, IGMP, IPv, LLC
- Tot sum, Min, Max, AVG, Std, Tot size, IAT, Number, Variance

## Source data types

The initial Spark inspection used `inferSchema=False`.
Therefore, all 39 columns were read as strings.

During ETL, numeric columns will be explicitly cast and validated.
`Protocol Type` will be treated as a categorical feature for modelling.

## Label strategy

Labels will be derived from the source directory:

| Source directory | attack_type | label |
|---|---|---:|
| Benign_Final | Benign | 0 |
| Attack directory | Directory name | 1 |

The original attack type will be retained for multiclass classification.

Broader attack-category mappings will be defined only after verification
against the dataset documentation.

## Validation limitations

The validation performed so far confirms header consistency only.
It does not establish:
- Row-level data validity
- Missing or malformed values
- Numeric conversion success
- Duplicate records
- Dataset completeness

These checks will be implemented during the ETL phase.
