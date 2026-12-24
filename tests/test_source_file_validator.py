
from pathlib import Path

from src.validators.file_validator import validate_csv_file


PROJECT_ROOT = Path(__file__).resolve().parents[1]

VALID_FILE = (
    PROJECT_ROOT
    / "data"
    / "source"
    / "customers"
    / "customers_valid.csv"
)

REQUIRED_COLUMNS = [
    "customer_id",
    "first_name",
    "last_name",
    "email"
]

ALLOWED_COLUMNS = REQUIRED_COLUMNS


def test_valid_customer_csv():
    result = validate_csv_file(
        VALID_FILE,
        REQUIRED_COLUMNS,
        ALLOWED_COLUMNS
    )

    assert result["is_valid"] is True
    assert result["errors"] == []
    assert result["row_count"] == 4


def test_customer_csv_headers():
    result = validate_csv_file(
        VALID_FILE,
        REQUIRED_COLUMNS,
        ALLOWED_COLUMNS
    )

    assert result["columns"] == REQUIRED_COLUMNS


def test_customer_csv_record_count():
    result = validate_csv_file(
        VALID_FILE,
        REQUIRED_COLUMNS,
        ALLOWED_COLUMNS
    )

    assert result["row_count"] == 4
