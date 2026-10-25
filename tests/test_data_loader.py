import pytest

from src.data_loader import load_csv


def test_load_csv_reports_empty_file(tmp_path):
    csv_file = tmp_path / "empty.csv"
    csv_file.write_text("")

    with pytest.raises(ValueError, match="CSV file is empty"):
        load_csv(csv_file)


def test_load_csv_reports_file_with_only_headers(tmp_path):
    csv_file = tmp_path / "headers_only.csv"
    csv_file.write_text("OrderDate,Sales\n")

    with pytest.raises(ValueError, match="no data rows"):
        load_csv(csv_file)


def test_load_csv_reports_unreadable_file(tmp_path):
    csv_file = tmp_path / "missing.csv"

    with pytest.raises(ValueError, match="Unable to read CSV file"):
        load_csv(csv_file)