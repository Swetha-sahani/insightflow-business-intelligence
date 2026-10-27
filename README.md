# InsightFlow — Business Intelligence Platform

InsightFlow is an interactive business intelligence dashboard built with Python, Pandas, SQL, SQLite, Streamlit, and Plotly. It helps users explore sales data, identify data-quality issues, calculate business metrics, and discover useful patterns through charts and SQL analysis.

## Problem Statement

Analyzing sales data manually can be time-consuming, especially when datasets contain missing values, duplicate records, or information spread across different categories and regions.

InsightFlow simplifies this process by bringing data-quality checks, business metrics, interactive visualizations, and database-based SQL analysis into one application.

## Features

### Data Upload and Quality
- Upload and preview CSV datasets.
- Identify missing values and calculate missing-value percentages.
- Detect duplicate rows and display a warning when missing values are present.
- Download a data-quality report.
- Download a CSV with duplicate rows removed.

### Business Analysis
- Calculate total sales, total profit, and average sales.
- Identify the categories with the highest sales and profit.
- Highlight categories with negative total profit.
- Analyze sales trends by month and category.
- Explore interactive charts using Plotly.

### Interactive Filtering
- Filter uploaded data by category and region.
- Update business metrics, insights, and charts using the selected data.
- Download the filtered dataset as a CSV file.

### SQL and SQLite
- Store sample sales data in a SQLite database.
- Execute SQL queries through Python and display results in the dashboard.
- Analyze category-wise sales and profit.
- Identify loss-making products.
- Explore monthly sales trends and regional performance.
- Calculate overall business performance using SQL aggregation.

## Technology Stack

- **Python** — Application logic and data processing
- **Pandas** — Data cleaning, transformation, and analysis
- **SQL** — Data querying and aggregation
- **SQLite** — Relational database
- **Streamlit** — Interactive web dashboard
- **Plotly** — Data visualization
- **pytest** — Automated testing
- **Git and GitHub** — Version control and project hosting

## Project Structure

```text
insightflow-business-intelligence/
├── app.py
├── insightflow.db
├── requirements.txt
├── README.md
├── sample_data/
│   ├── loss_test.csv
│   ├── sales.csv
│   └── sales_test.csv
├── src/
│   ├── database.py
│   ├── data_loader.py
│   ├── data_quality.py
│   ├── insights.py
│   └── sql/
│       └── analysis_queries.sql
└── tests/
    ├── test_data_loader.py
    └── test_data_quality.py
```

## Setup and Installation (Windows)

### 1. Clone the repository

```powershell
git clone https://github.com/Swetha-sahani/insightflow-business-intelligence.git
cd insightflow-business-intelligence
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Run the application

```powershell
python -m streamlit run app.py
```

Open the local URL displayed in the terminal. Upload `sample_data/sales.csv` to explore the dashboard.

**Note:** Python's built-in `sqlite3` module is used to connect to SQLite. A separate SQLite Python package is not required.

## SQL Analysis

The reusable SQL queries are available in `src/sql/analysis_queries.sql`.

The queries demonstrate:
1. Category-wise sales and profit aggregation.
2. Identification of loss-making products.
3. Monthly sales analysis.
4. Regional sales and profit comparison.
5. Overall business performance metrics.

These queries use SQL operations such as `SELECT`, `WHERE`, `GROUP BY`, `ORDER BY`, `SUM`, `AVG`, and `COUNT`.

## Run Automated Tests

Activate the virtual environment and execute:

```powershell
python -m pytest -q
```

The project currently includes automated tests for CSV loading and data-quality functions.

## Sample Dataset Results

Using the included `sample_data/sales.csv` dataset:

| Metric | Result |
|---|---:|
| Total sales | $177,000.00 |
| Total profit | $22,500.00 |
| Average sales per row | $22,125.00 |
| Technology sales | $132,000.00 |
| Technology profit | $20,000.00 |
| Furniture sales | $45,000.00 |
| Furniture profit | $2,500.00 |
| January 2026 sales | $80,000.00 |
| February 2026 sales | $23,000.00 |
| March 2026 sales | $74,000.00 |

These values are calculated from the included sample dataset and are provided as an example of the application's analysis.

## Future Improvements

- Add more flexible date and numeric filters.
- Improve handling of missing values and incorrect data types.
- Expand automated tests for database queries and interactive features.
- Add additional business KPIs and visualizations.
- Improve database initialization and data import workflows.

## Author

**Swetha Sahani**

GitHub: [Swetha-sahani](https://github.com/Swetha-sahani)

## 📸 Application Screenshots

### 1. InsightFlow Dashboard
![InsightFlow Dashboard](insightflow_dashboard.png)

### 2. Business Metrics and Charts
![Business Metrics](insightflow_metrics.png)

### 3. Data Quality Checks
![Data Quality Checks](insightflow_data_quality.png)

### 4. SQL Database Analysis
![SQL Database Analysis](insightflow_sql_analysis.png)
