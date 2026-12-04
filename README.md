# Walmart Sales Dashboard

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://walmart-sales-dashboard-nrskytkuhtfilz3qbuioct.streamlit.app/)

## Project Overview
An interactive retail analytics dashboard for exploring historical weekly sales, store performance and holiday trends using Python, pandas and Streamlit.

## Business Objectives
Identify high-performing stores, peak sales weeks and differences between holiday and non-holiday sales to support retail performance analysis.

## Technology Stack
| Technology | Purpose |
|---|---|
| Python | Application logic |
| pandas | CSV parsing, validation, filtering, aggregation and export |
| Streamlit | Dashboard, filters, KPI cards, charts and interactive tables |
| HTML/CSS | Custom branded header and KPI card styling |
| GitHub | Source code and documentation |
| Streamlit Community Cloud | Hosted application |

## Dataset and Results
The demonstrated selection covers 45 stores and 6,435 records from 5 February 2010 to 26 October 2012.

| KPI | Value |
|---|---:|
| Total sales | 6,737,218,987.11 |
| Average sales per store-week | 1,046,964.88 |
| Number of stores | 45 |
| Highest-selling store | Store 20 |
| Store 20 total sales | 301,397,792.46 |
| Peak weekly sales date | 24 December 2010 |
| Peak combined weekly sales | 80,931,415.60 |

Holiday weeks show higher average sales than non-holiday weeks in the demonstrated selection. This is descriptive, not evidence of a causal holiday effect. Sales units are as provided by the dataset.

## Features and Screenshots
### 1. CSV Upload and Validation
Accepts a CSV, trims column names, validates required fields, parses dates and checks numeric values and holiday flags.

![CSV upload interface](screenshots/upload-interface.png)

### 2. KPI Cards and Weekly Sales Trend
Filter by store and date range. Calculate total sales, average sales per store-week row and unique store count. Aggregate weekly sales by date for the line chart.

![Sales KPIs and trend](screenshots/sales-kpis.png)

### 3. Store Performance
Group sales by store and display total sales in a bar chart.

![Store comparison](screenshots/store-comparison.png)

### 4. Holiday Analysis
Compare mean weekly sales grouped by Holiday_Flag.

![Holiday comparison](screenshots/holiday-comparison.png)

### 5. Sales Highlights and Export
Identify the top store and peak sales week using idxmax. Display filtered records and download them as CSV.

![Sales highlights and table](screenshots/sales-highlights.png)

## Dataset Requirements
| Column | Description |
|---|---|
| Store | Positive integer store identifier |
| Date | DD-MM-YYYY date |
| Weekly_Sales | Numeric weekly sales |
| Holiday_Flag | 0 = non-holiday; 1 = holiday |

Temperature, Fuel_Price, CPI and Unemployment are additional fields visible in the demonstrated dataset, but are not used in current KPI calculations.

## Workflow
CSV upload → validation → store/date filtering → pandas groupby and aggregation → KPI cards and visualizations → sales highlights → CSV export.

## Run Locally
```bash
git clone https://github.com/maheshmk30061999-ai/walmart-sales-dashboard.git
cd walmart-sales-dashboard
pip install -r requirements.txt
streamlit run app1.py
```
Upload your own compatible CSV file.

## Repository Structure
```text
walmart-sales-dashboard/
├── app1.py
├── requirements.txt
├── README.md
└── screenshots/
    ├── upload-interface.png
    ├── sales-kpis.png
    ├── store-comparison.png
    ├── holiday-comparison.png
    └── sales-highlights.png
```

## Limitations and Future Improvements
This is descriptive historical analytics, not a forecasting model. Results depend on the uploaded data and selected filters. Check duplicate store-week rows before analysis. Future improvements include year-over-year comparisons, duplicate detection and additional retail KPIs.

## Author
Mahesh S
