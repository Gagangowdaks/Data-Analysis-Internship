from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parents[1]
RAW = BASE / "data" / "raw"
EVIDENCE = BASE / "evidence"

FILES = {
    "appointments": ("da_healthcare_appointments.csv", "appointment_id"),
    "satisfaction": ("sunrise_patient_satisfaction.csv", "survey_id"),
    "resources": ("sunrise_resource_utilisation.csv", "record_id"),
}

inventory = []
report = []

for name, (filename, id_column) in FILES.items():
    path = RAW / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing dataset: {path}")

    df = pd.read_csv(path)
    missing = int(df.isna().sum().sum())
    duplicate_rows = int(df.duplicated().sum())
    duplicate_ids = int(df[id_column].duplicated().sum())

    inventory.append({
        "dataset": filename,
        "rows": len(df),
        "columns": len(df.columns),
        "missing_cells": missing,
        "duplicate_rows": duplicate_rows,
        "duplicate_ids": duplicate_ids,
        "column_names": ", ".join(df.columns),
    })

    report.append(f"DATASET: {filename}")
    report.append(f"Rows: {len(df)}")
    report.append(f"Columns: {len(df.columns)}")
    report.append(f"Missing cells: {missing}")
    report.append(f"Duplicate rows: {duplicate_rows}")
    report.append(f"Duplicate IDs: {duplicate_ids}")

    missing_by_column = df.isna().sum()
    for column, count in missing_by_column.items():
        if count:
            report.append(f"Missing in {column}: {int(count)}")

    if name == "resources":
        checks = [
            ("occupied_beds", "total_beds"),
            ("icu_beds_occupied", "icu_beds_total"),
            ("surgeries_completed", "surgeries_scheduled"),
        ]
        for actual, limit in checks:
            count = int((df[actual] > df[limit]).sum())
            report.append(
                f"WARNING - {actual} exceeds {limit}: {count} records"
            )

    if name == "appointments":
        report.append(
            f"No-show records: {int((df['no_show'] == 1).sum())}"
        )

    report.append("")

EVIDENCE.mkdir(parents=True, exist_ok=True)
pd.DataFrame(inventory).to_csv(
    EVIDENCE / "data_inventory.csv", index=False
)
(EVIDENCE / "data_quality_report.txt").write_text(
    "\n".join(report), encoding="utf-8"
)

print("DATA QUALITY VALIDATION COMPLETED")
print("Inventory:", EVIDENCE / "data_inventory.csv")
print("Report:", EVIDENCE / "data_quality_report.txt")
print("\n" + "\n".join(report))
