import pandas as pd


def summarize_metrics(df, sales_column, profit_column):
    """Return total sales, total profit, and average sales for the dataset."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    for column in [sales_column, profit_column]:
        if column not in df.columns:
            raise ValueError(f"Column '{column}' not found in the dataset.")

    for column in [sales_column, profit_column]:
        if not pd.api.types.is_numeric_dtype(df[column]):
            raise TypeError(f"Column '{column}' must contain numeric data.")

    return {
        "total_sales": float(df[sales_column].sum()),
        "total_profit": float(df[profit_column].sum()),
        "average_sales": float(df[sales_column].mean()),
    }
