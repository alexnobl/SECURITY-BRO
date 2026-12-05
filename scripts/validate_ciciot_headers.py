
import csv
from pathlib import Path
from securitybro.config import settings

DATA_DIR = Path("data/raw/ciciot2023/files/CSV")
EXPECTED_COLUMN_COUNT = 39

csv_files = sorted(DATA_DIR.rglob("*.csv"))

print(f"CSV files found: {len(csv_files)}")

valid_files = 0
invalid_files = []

reference_header = None

for file_path in csv_files:
    try:
        with file_path.open("r", encoding="utf-8-sig", newline="") as file:
            header = next(csv.reader(file), None)

        if not header:
            invalid_files.append((file_path, "Empty file"))
            continue

        if reference_header is None:
            reference_header = header

        issues = []

        if len(header) != EXPECTED_COLUMN_COUNT:
            issues.append(f"{len(header)} columns")

        if header != reference_header:
            issues.append("Header differs from reference")

        if issues:
            invalid_files.append((file_path, ", ".join(issues)))
        else:
            valid_files += 1

    except Exception as error:
        invalid_files.append((file_path, str(error)))

print(f"\nValid files: {valid_files}")
print(f"Invalid files: {len(invalid_files)}")

if invalid_files:
    print("\nISSUES:")
    for path, reason in invalid_files:
        print(f"{path}: {reason}")
else:
    print("\nAll CSV files have matching headers.")