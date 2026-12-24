
import csv
from pathlib import Path


def validate_csv_file(
    file_path,
    required_columns,
    allowed_columns=None
):
    """
    Validate a CSV source file against its specification.

    Checks:
    1. File existence
    2. CSV extension
    3. File is not empty
    4. Header availability
    5. Duplicate headers
    6. Mandatory columns
    7. Unexpected columns
    8. Data record availability
    """

    file_path = Path(file_path)

    result = {
        "is_valid": False,
        "errors": [],
        "columns": [],
        "row_count": 0
    }

    # Check 1: File existence
    if not file_path.exists():
        result["errors"].append(
            "Source file does not exist."
        )
        return result

    # Check 2: File extension
    if file_path.suffix.lower() != ".csv":
        result["errors"].append(
            "Invalid file format. Expected CSV."
        )
        return result

    # Check 3: Empty file
    if file_path.stat().st_size == 0:
        result["errors"].append(
            "Source file is empty."
        )
        return result

    try:
        with file_path.open(
            mode="r",
            encoding="utf-8-sig",
            newline=""
        ) as file:

            reader = csv.reader(file)

            headers = next(reader, None)

            # Check 4: Header availability
            if not headers:
                result["errors"].append(
                    "CSV header is missing."
                )
                return result

            headers = [
                header.strip() for header in headers
            ]

            result["columns"] = headers

            # Check 5: Duplicate headers
            if len(headers) != len(set(headers)):
                result["errors"].append(
                    "Duplicate column headers found."
                )

            # Check 6: Mandatory columns
            missing_columns = [
                column
                for column in required_columns
                if column not in headers
            ]

            if missing_columns:
                result["errors"].append(
                    f"Missing mandatory columns: {missing_columns}"
                )

            # Check 7: Unexpected columns
            if allowed_columns is not None:
                unexpected_columns = [
                    column
                    for column in headers
                    if column not in allowed_columns
                ]

                if unexpected_columns:
                    result["errors"].append(
                        f"Unexpected columns: {unexpected_columns}"
                    )

            # Check 8: Data records
            result["row_count"] = sum(
                1 for row in reader
            )

            if result["row_count"] == 0:
                result["errors"].append(
                    "CSV contains no data records."
                )

    except (UnicodeDecodeError, csv.Error, OSError) as error:
        result["errors"].append(
            f"Unable to read CSV file: {error}"
        )

    result["is_valid"] = len(result["errors"]) == 0

    return result
