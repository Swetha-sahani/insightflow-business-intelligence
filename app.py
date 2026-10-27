
import streamlit as st
import pandas as pd
import plotly.express as px

from src.data_loader import load_csv
from src.data_quality import (
    check_missing_values,
    check_duplicates,
    generate_quality_report,
)
from src.insights import summarize_metrics
from src.database import get_category_summary


st.title("InsightFlow")
st.write(
    "Upload a CSV file to review data quality "
    "and key business metrics."
)

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"],
)

# SQL analysis from the saved SQLite database
st.divider()
st.subheader("SQL Database Analysis")

try:
    sql_summary = get_category_summary()
    st.write("Category-wise sales and profit from SQLite:")
    st.dataframe(sql_summary, use_container_width=True)
except Exception as exc:
    st.warning(f"Could not load SQL database analysis: {exc}")


if uploaded_file is not None:
    try:
        df = load_csv(uploaded_file)

        # Data preview
        st.subheader("Data Preview")
        st.dataframe(df.head(), use_container_width=True)

        # Data quality
        st.subheader("Data Quality")

        missing_values = check_missing_values(df)

        missing_percentages = (
            missing_values.div(len(df)).mul(100)
            if len(df) > 0
            else missing_values.astype(float)
        )

        missing_summary = pd.DataFrame(
            {
                "Missing Count": missing_values,
                "Missing Percentage": missing_percentages,
            }
        )

        missing_summary.index.name = "Column"
        st.dataframe(missing_summary, use_container_width=True)
        
        columns_with_missing = missing_values[missing_values > 0]

        if not columns_with_missing.empty:
            st.warning(
                "Some columns contain missing values. "
                "Review the table above before using this data."
            )
        else:
            st.success("No missing values found in the uploaded data.")


        st.write(f"Duplicate rows: {check_duplicates(df)}")

        # Download quality report
        quality_report = generate_quality_report(df)
        quality_df = pd.DataFrame([quality_report])

        st.download_button(
            label="Download quality report as CSV",
            data=quality_df.to_csv(index=False),
            file_name="quality_report.csv",
            mime="text/csv",
        )

        # Download cleaned data
        cleaned_df = df.drop_duplicates().copy()

        st.download_button(
            label="Download cleaned CSV",
            data=cleaned_df.to_csv(index=False),
            file_name="cleaned_data.csv",
            mime="text/csv",
        )

        
        # Interactive data filters
        st.subheader("Filter Your Data")

        filtered_df = df.copy()

        filter_col1, filter_col2 = st.columns(2)

        if "Category" in filtered_df.columns:
            categories = sorted(
                filtered_df["Category"].dropna().unique().tolist(),
                key=str,
            )

            selected_categories = filter_col1.multiselect(
                "Select Categories",
                options=categories,
                default=categories,
            )

            filtered_df = filtered_df[
                filtered_df["Category"].isin(selected_categories)
            ]

        if "Region" in filtered_df.columns:
            regions = sorted(
                filtered_df["Region"].dropna().unique().tolist(),
                key=str,
            )

            selected_regions = filter_col2.multiselect(
                "Select Regions",
                options=regions,
                default=regions,
            )

            filtered_df = filtered_df[
                filtered_df["Region"].isin(selected_regions)
            ]

        st.write(f"Filtered records: {len(filtered_df)}")
        
        st.download_button(
            label="Download filtered data as CSV",
            data=filtered_df.to_csv(index=False),
            file_name="filtered_data.csv",
            mime="text/csv",
        )


        # Use filtered data for metrics, insights, and charts
        df = filtered_df


        # Business metrics
        if "Sales" in df.columns and "Profit" in df.columns:
            try:
                metrics = summarize_metrics(df, "Sales", "Profit")

                st.subheader("Business Metrics")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Total Sales",
                    f"${metrics['total_sales']:,.2f}",
                )
                col2.metric(
                    "Total Profit",
                    f"${metrics['total_profit']:,.2f}",
                )
                col3.metric(
                    "Average Sales",
                    f"${metrics['average_sales']:,.2f}",
                )

            except Exception as exc:
                st.warning(f"Could not calculate sales metrics: {exc}")
        else:
            st.info(
                "Upload a CSV with 'Sales' and 'Profit' columns "
                "to show business metrics."
            )

        # Business insights
        st.subheader("Business Insights")

        if "Category" not in df.columns or "Sales" not in df.columns:
            st.info(
                "Upload a CSV with 'Category' and 'Sales' columns "
                "to show business insights."
            )
        else:
            category_sales_data = df[["Category", "Sales"]].copy()

            category_sales_data["Sales"] = pd.to_numeric(
                category_sales_data["Sales"],
                errors="coerce",
            )

            category_sales_data = category_sales_data.dropna(
                subset=["Category", "Sales"]
            )

            if category_sales_data.empty:
                st.info("No valid Category and Sales values are available.")
            else:
                category_totals = category_sales_data.groupby(
                    "Category",
                    as_index=False,
                    sort=False,
                )["Sales"].sum()

                top_category = category_totals.loc[
                    category_totals["Sales"].idxmax()
                ]

                insight_col1, insight_col2 = st.columns(2)

                insight_col1.metric(
                    "Top Sales Category",
                    str(top_category["Category"]),
                )
                insight_col2.metric(
                    "Total Sales",
                    f"${top_category['Sales']:,.2f}",
                )

        # Profit analysis
        if "Category" not in df.columns or "Profit" not in df.columns:
            st.info(
                "Upload a CSV with 'Category' and 'Profit' columns "
                "to show profit insights."
            )
        else:
            category_profit_data = df[["Category", "Profit"]].copy()

            category_profit_data["Profit"] = pd.to_numeric(
                category_profit_data["Profit"],
                errors="coerce",
            )

            category_profit_data = category_profit_data.dropna(
                subset=["Category", "Profit"]
            )

            if category_profit_data.empty:
                st.info("No valid Category and Profit values are available.")
            else:
                category_profit_totals = category_profit_data.groupby(
                    "Category",
                    as_index=False,
                    sort=False,
                )["Profit"].sum()

                top_profit_category = category_profit_totals.loc[
                    category_profit_totals["Profit"].idxmax()
                ]

                profit_col1, profit_col2 = st.columns(2)

                profit_col1.metric(
                    "Top Profit Category",
                    str(top_profit_category["Category"]),
                )
                profit_col2.metric(
                    "Total Profit",
                    f"${top_profit_category['Profit']:,.2f}",
                )

                loss_making_categories = category_profit_totals.loc[
                    category_profit_totals["Profit"] < 0,
                    ["Category", "Profit"],
                ].rename(columns={"Profit": "Total Profit"})

                st.write("Categories with negative total profit:")

                if loss_making_categories.empty:
                    st.info("No category has negative total profit.")
                else:
                    st.dataframe(
                        loss_making_categories,
                        use_container_width=True,
                    )

        # Sales by category chart
        if "Category" in df.columns and "Sales" in df.columns:
            chart_data = df[["Category", "Sales"]].copy()

            chart_data["Sales"] = pd.to_numeric(
                chart_data["Sales"],
                errors="coerce",
            )

            chart_data = chart_data.dropna(
                subset=["Category", "Sales"]
            )

            category_sales = chart_data.groupby(
                "Category",
                as_index=False,
            )["Sales"].sum()

            fig = px.bar(
                category_sales,
                x="Category",
                y="Sales",
                title="Total Sales by Category",
                color="Category",
            )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info(
                "Upload a CSV with 'Category' and 'Sales' columns "
                "to show the category chart."
            )

        # Monthly sales chart
        if "OrderDate" in df.columns and "Sales" in df.columns:
            try:
                df_dates = df.copy()

                df_dates["OrderDate"] = pd.to_datetime(
                    df_dates["OrderDate"],
                    errors="coerce",
                )

                df_dates["Sales"] = pd.to_numeric(
                    df_dates["Sales"],
                    errors="coerce",
                )

                monthly_sales = (
                    df_dates.dropna(
                        subset=["OrderDate", "Sales"]
                    )
                    .assign(
                        Month=lambda x: (
                            x["OrderDate"]
                            .dt.to_period("M")
                            .dt.to_timestamp()
                        )
                    )
                    .groupby("Month", as_index=False)["Sales"]
                    .sum()
                    .sort_values("Month")
                )

                if not monthly_sales.empty:
                    fig = px.line(
                        monthly_sales,
                        x="Month",
                        y="Sales",
                        title="Monthly Total Sales",
                    )

                    fig.update_xaxes(
                        type="date",
                        tickmode="array",
                        tickvals=monthly_sales["Month"],
                        ticktext=monthly_sales["Month"].dt.strftime(
                            "%b %Y"
                        ),
                        range=[
                            monthly_sales["Month"].min()
                            - pd.Timedelta(days=15),
                            monthly_sales["Month"].max()
                            + pd.Timedelta(days=15),
                        ],
                    )

                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info(
                        "No valid dates found in the OrderDate column."
                    )

            except Exception as exc:
                st.warning(
                    f"Could not create monthly sales chart: {exc}"
                )
        else:
            st.info(
                "Upload a CSV with 'OrderDate' and 'Sales' columns "
                "to show the monthly sales trend."
            )

    except Exception as exc:
        st.error(f"Unable to process the uploaded CSV: {exc}")
