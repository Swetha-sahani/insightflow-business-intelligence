import pandas as pd


def load_csv(file_path):
    if not file_path:
        raise ValueError("File path is required.")

    try:
        df = pd.read_csv(file_path)
    except pd.errors.EmptyDataError as exc:
        raise ValueError("CSV file is empty or does not contain column headers.") from exc
    except (FileNotFoundError, OSError, ValueError) as exc:
        raise ValueError(
            "Unable to read CSV file. Check that it is a valid, readable CSV."
        ) from exc

    if df.empty:
        raise ValueError("CSV file contains column headers but no data rows.")

    return df
