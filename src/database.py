
import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "insightflow.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def get_category_summary():
    conn = get_connection()

    query = """
    SELECT
        Category,
        SUM(Sales) AS TotalSales,
        SUM(Profit) AS TotalProfit
    FROM sales
    GROUP BY Category
    ORDER BY TotalSales DESC;
    """

    df = pd.read_sql_query(query, conn)
    conn.close()

    return df
