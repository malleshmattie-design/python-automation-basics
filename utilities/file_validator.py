---

import os
import csv
import json


def validate_file_exists(file_path):
    """Check if a file exists at the given path."""
    assert os.path.exists(file_path), f"File not found: {file_path}"
    return True


def validate_file_not_empty(file_path):
    """Check if a file is not empty."""
    assert os.path.getsize(file_path) > 0, f"File is empty: {file_path}"
    return True


def validate_csv_headers(file_path, expected_headers):
    """Validate that CSV file contains expected headers."""
    with open(file_path, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        actual_headers = reader.fieldnames
        for header in expected_headers:
            assert header in actual_headers, f"Missing header: {header}"
    return True


def validate_csv_row_count(file_path, min_rows=1):
    """Validate CSV has minimum number of data rows."""
    with open(file_path, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        rows = list(reader)
        assert len(rows) >= min_rows, f"Expected at least {min_rows} rows, got {len(rows)}"
    return True


def validate_json_keys(file_path, expected_keys):
    """Validate that JSON file contains expected keys."""
    with open(file_path, encoding="utf-8") as jsonfile:
        data = json.load(jsonfile)
        for key in expected_keys:
            assert key in data, f"Missing key in JSON: {key}"
    return True


def validate_json_not_empty(file_path):
    """Validate JSON file is not empty."""
    with open(file_path, encoding="utf-8") as jsonfile:
        data = json.load(jsonfile)
        assert data, "JSON file is empty or has no data"
    return True


def validate_file_extension(file_path, expected_extension):
    """Validate file has the correct extension."""
    _, ext = os.path.splitext(file_path)
    assert ext.lower() == expected_extension.lower(), \
        f"Expected extension {expected_extension}, got {ext}"
    return True


# --- Sample usage as tests ---

if __name__ == "__main__":
    # Example: validate a sample JSON file
    sample_data = {"id": 1, "name": "Mallesh", "role": "Technical Lead"}
    with open("sample.json", "w") as f:
        json.dump(sample_data, f)

    validate_file_exists("sample.json")
    validate_file_not_empty("sample.json")
    validate_json_keys("sample.json", ["id", "name", "role"])
    validate_json_not_empty("sample.json")

    print("All file validations passed!")

---
