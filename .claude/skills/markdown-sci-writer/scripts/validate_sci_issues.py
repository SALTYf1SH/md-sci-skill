#!/usr/bin/env python3
"""Validate SCI-MD issues CSV schema and status."""

import csv
import sys
import argparse
from pathlib import Path

REQUIRED_COLUMNS = [
    "ID", "Phase", "Title", "Description", 
    "Target_Citations", "Visualization", "Acceptance", 
    "Status", "Verified_Citations", "Notes"
]

ALLOWED_STATUS = {"TODO", "DOING", "DONE", "SKIP"}
ALLOWED_PHASES = {"Kickoff", "Research", "Writing", "Refinement", "QA"}

def validate_csv(path: Path):
    if not path.exists():
        print(f"Error: File not found: {path}")
        return 1

    with path.open("r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        
        # Validate headers
        headers = reader.fieldnames
        missing = [h for h in REQUIRED_COLUMNS if h not in headers]
        if missing:
            print(f"Error: Missing columns: {missing}")
            return 1
            
        rows = list(reader)
        
    errors = 0
    stats = {"TODO": 0, "DOING": 0, "DONE": 0, "SKIP": 0}
    
    for i, row in enumerate(rows, start=2):
        status = row.get("Status", "").strip()
        phase = row.get("Phase", "").strip()
        
        if status not in ALLOWED_STATUS:
            print(f"Row {i}: Invalid Status '{status}'")
            errors += 1
        else:
            stats[status] += 1
            
        if phase not in ALLOWED_PHASES:
            print(f"Row {i}: Warning - Phase '{phase}' not in standard list.")
            # Warning only
            
        # Check numeric
        try:
            int(row.get("Target_Citations", 0))
            int(row.get("Verified_Citations", 0))
        except ValueError:
            print(f"Row {i}: Citations must be integers.")
            errors += 1

    if errors:
        print(f"Validation failed with {errors} errors.")
        return 1
        
    print("Validation passed!")
    print(f"Stats: {stats}")
    return 0

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_file", help="Path to issues.csv")
    args = parser.parse_args()
    
    return validate_csv(Path(args.csv_file))

if __name__ == "__main__":
    sys.exit(main())
