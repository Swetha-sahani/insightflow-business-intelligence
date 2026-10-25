# InsightFlow Business Intelligence Platform

InsightFlow is a beginner-friendly Streamlit dashboard for exploring business data from a CSV file. Upload a dataset to review its quality, see key sales and profit metrics, and explore category and monthly sales charts.

## Problem It Solves

Small teams and learners often need a quick way to inspect sales data without manually calculating summaries or building charts. InsightFlow brings basic data-quality checks and business summaries into one interactive dashboard.

## Features

- Upload and preview a CSV file.
- View missing-value counts and percentages for each column, plus a duplicate-row count.
- Download a quality report and a CSV with duplicate rows removed.
- View total sales, total profit, and average sales when the required numeric columns are available.
- Identify the category with the highest total sales and the category with the highest total profit.
- List categories with negative total profit, or show a message when there are none.
- Explore a bar chart of total sales by category and a monthly sales trend.
- Handle empty, unreadable, and header-only CSV files with clear error messages.

Insights and charts are calculated from the uploaded data. Some sections require particular column names, such as `Category`, `Sales`, `Profit`, or `OrderDate`; the dashboard explains when required columns are unavailable.

## Technology Stack

- **Python** for application logic
- **Pandas** for loading, cleaning, and summarizing tabular data
- **Streamlit** for the interactive dashboard
- **Plotly** for charts
- **pytest** for automated tests

## Project Structure

```text
insightflow-business-intelligence/
├── app.py
├── README.md
├── requirements.txt
├── sample_data/
│   ├── loss_test.csv
│   ├── sales.csv
│   └── sales_test.csv
├── src/
│   ├── data_loader.py
│   ├── data_quality.py
│   └── insights.py
└── tests/
	├── test_data_loader.py
	└── test_data_quality.py
```

## Setup and Run on Windows

Open PowerShell in the project folder and create a virtual environment:

```powershell
py -m venv .venv
```

Activate it and install the dependencies:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Start the dashboard:

```powershell
python -m streamlit run app.py
```

Streamlit will print a local URL in the terminal. Open that URL in your browser, then upload a CSV file. To try the included example, select `sample_data/sales.csv`.

## Run Tests

With the virtual environment activated, run:

```powershell
python -m pytest -q
```

## Example Insights

Upload `sample_data/sales.csv` to see these results:

| Insight | Example result |
| --- | ---: |
| Total sales | $177,000.00 |
| Total profit | $22,500.00 |
| Average sales per row | $22,125.00 |
| Highest-sales category | Technology: $132,000.00 |
| Highest-profit category | Technology: $20,000.00 |
| Furniture total profit | $2,500.00 |
| January 2026 sales | $80,000.00 |
| February 2026 sales | $23,000.00 |
| March 2026 sales | $74,000.00 |

The sample has no missing values or duplicate rows, and neither category has a negative total profit.
