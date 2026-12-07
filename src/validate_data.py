"""Validate the fictional SWYNEX internship practice dataset."""
from __future__ import annotations
import csv
import re
import sys
from pathlib import Path

REQUIRED_COLUMNS = ["run_id", "stage", "status", "duration_seconds", "version"]
ALLOWED_STAGES = {"received", "processing", "shipped", "complete"}
ALLOWED_STATUSES = {"pending", "open", "closed"}
ALLOWED_VERSIONS = {f"Version {n}" for n in range(1, 6)}
RUN_ID_PATTERN = re.compile(r"^RUN-\d{4}$")


def validate_rows(rows: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    seen_ids: set[str] = set()
    for line_no, row in enumerate(rows, start=2):
        for field in REQUIRED_COLUMNS:
            if not row.get(field, "").strip():
                errors.append(f"Row {line_no}: missing required value: {field}")
        run_id = row.get("run_id", "").strip()
        if run_id:
            if not RUN_ID_PATTERN.fullmatch(run_id):
                errors.append(f"Row {line_no}: invalid run_id format: {run_id}")
            if run_id in seen_ids:
                errors.append(f"Row {line_no}: duplicate run_id: {run_id}")
            seen_ids.add(run_id)
        stage = row.get("stage", "").strip()
        if stage and stage not in ALLOWED_STAGES:
            errors.append(f"Row {line_no}: unsupported stage: {stage}")
        status = row.get("status", "").strip()
        if status and status not in ALLOWED_STATUSES:
            errors.append(f"Row {line_no}: unsupported status: {status}")
        version = row.get("version", "").strip()
        if version and version not in ALLOWED_VERSIONS:
            errors.append(f"Row {line_no}: unsupported version: {version}")
        duration = row.get("duration_seconds", "").strip()
        if duration:
            try:
                if int(duration) < 0:
                    errors.append(f"Row {line_no}: duration_seconds must be >= 0")
            except ValueError:
                errors.append(f"Row {line_no}: duration_seconds must be an integer")
    return errors


def validate_csv(path: Path) -> tuple[int, list[str]]:
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != REQUIRED_COLUMNS:
            return 0, [f"Header mismatch. Expected: {','.join(REQUIRED_COLUMNS)}"]
        rows = list(reader)
    return len(rows), validate_rows(rows)


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data/practice-data.csv")
    if not path.exists():
        print(f"ERROR: file not found: {path}")
        return 2
    count, errors = validate_csv(path)
    print(f"Records checked: {count}")
    if errors:
        print(f"VALIDATION: FAIL ({len(errors)} issue(s))")
        for error in errors:
            print(f"- {error}")
        return 1
    print("VALIDATION: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
