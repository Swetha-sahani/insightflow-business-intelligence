import pandas as pd


def check_missing_values(df):
    """Return the number of missing values in each column."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    # Count missing values column by column.
    return df.isna().sum()


def check_duplicates(df):
    """Return the number of duplicate rows in the DataFrame."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    # Count rows that appear more than once.
    return int(df.duplicated().sum())


def generate_quality_report(df):
    """Return a summary of dataset quality issues."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    missing_values = check_missing_values(df)

    return {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "total_missing_values": int(missing_values.sum()),
        "duplicate_row_count": check_duplicates(df),
    }
