import pandas as pd

from src.data_quality import (
	check_duplicates,
	check_missing_values,
	generate_quality_report,
)


def test_check_missing_values_counts_missing_values_by_column():
	df = pd.DataFrame({"name": ["Ava", None], "sales": [None, 100]})

	result = check_missing_values(df)

	assert result.to_dict() == {"name": 1, "sales": 1}


def test_check_duplicates_counts_duplicate_rows():
	df = pd.DataFrame({"name": ["Ava", "Ben", "Ava"], "sales": [100, 200, 100]})

	result = check_duplicates(df)

	assert result == 1


def test_generate_quality_report_summarizes_data_quality():
	df = pd.DataFrame({"name": ["Ava", "Ava", None], "sales": [100, 100, 200]})

	result = generate_quality_report(df)

	assert result == {
		"total_rows": 3,
		"total_columns": 2,
		"total_missing_values": 1,
		"duplicate_row_count": 1,
	}
