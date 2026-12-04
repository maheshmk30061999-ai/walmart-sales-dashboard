# Walmart Sales Dashboard

## Overview
An interactive retail analytics dashboard built using Python, pandas and Streamlit to explore historical weekly sales, store performance and holiday trends.

## Live Application
[Open the Walmart Sales Dashboard](https://walmart-sales-dashboard-nrskytkuhtfilz3qbuioct.streamlit.app/)

Upload a compatible Walmart CSV to activate the dashboard.

## Demonstrated Results

The supplied dashboard screenshots show the following results for all 45 stores, from 5 February 2010 to 26 October 2012.

| KPI | Value |
| --- | ---: |
| Records | 6,435 |
| Stores | 45 |
| Total sales | 6,737,218,987.11 |
| Average sales per store-week | 1,046,964.88 |
| Highest-selling store | Store 20 |
| Store 20 total sales | 301,397,792.46 |
| Peak sales week | 24 December 2010 |
| Peak combined weekly sales | 80,931,415.60 |

Holiday weeks show higher average sales than non-holiday weeks in the demonstrated selection. These observations describe this dataset, not a causal estimate of holiday impact.

## Dashboard Design and Implementation

- Streamlit: page layout, CSV uploader, sidebar filters, metric cards, line and bar charts, interactive table and download button.
- pandas: CSV parsing, date conversion, numeric validation, filtering, groupby, sum, mean, unique counts and peak identification.
- HTML/CSS: branded blue header and custom KPI card styling.
- Additional displayed dataset fields: Temperature, Fuel_Price, CPI and Unemployment. These are visible in the table but are not used in the current KPI calculations.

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
