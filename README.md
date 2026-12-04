# Walmart Sales Dashboard

## Overview
An interactive retail analytics dashboard built using Python, pandas and Streamlit to explore historical weekly sales, store performance and holiday trends.

## Business Questions
- Which stores generate the highest total sales?
- Which weeks have the highest combined sales?
- How do average holiday and non-holiday sales compare?

## Features
- CSV upload and validation of required fields, dates and numeric values.
- Store and date-range filters.
- KPI cards for total sales, average sales per store-week row and number of stores.
- Weekly sales trend and store-wise sales charts.
- Holiday versus non-holiday average sales comparison.
- Automatically generated sales highlights, filtered data table and CSV download.

## Dataset Format
Upload a CSV containing these columns:

| Column | Description |
| --- | --- |
| Store | Positive integer store identifier |
| Date | Date in DD-MM-YYYY format |
| Weekly_Sales | Numeric weekly sales |
| Holiday_Flag | 0 for non-holiday, 1 for holiday |

## Workflow
CSV upload → validation → filtering → aggregation → KPI calculation → charts and insights → export.

## Run Locally
```bash
git clone https://github.com/maheshmk30061999-ai/walmart-sales-dashboard.git
cd walmart-sales-dashboard
pip install -r requirements.txt
streamlit run app1.py
```
Upload your own compatible CSV to begin.

## Limitations
The dashboard performs descriptive historical analysis, not forecasting. Results depend on the uploaded data and selected filters. Average sales assumes one row per store-week; duplicate records should be checked upstream. No fixed business findings are claimed without a specific dataset.

## Future Improvements
Add year-over-year comparisons, duplicate checks, screenshots and additional retail KPIs.

## Author
Mahesh S
