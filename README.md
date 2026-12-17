# Walmart Sales Dashboard

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://walmart-sales-dashboard-nrskytkuhtfilz3qbuioct.streamlit.app/)

![Store and holiday comparison from the original dataset](dashboard_evidence.png)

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

## Reproduced analytics evidence

The original 6,435-row CSV was independently checked: 45 stores, total sales 6,737,218,987.11, no duplicate store-week keys, Store 20 leads, and 24 December 2010 is the peak combined week. Holiday average sales were 1,122,887.89 vs 1,041,256.38 on non-holiday weeks (+7.84%). This is a descriptive comparison, not causation.

Run [validate_kpis.py](validate_kpis.py) with your own original CSV: `pip install pandas matplotlib` then `python validate_kpis.py "Walmart (1).csv"`. This recreates the evidence chart; the deployed app remains unchanged.

## Runtime verification — 17 Dec 2026

A live smoke test used four synthetic store-week records covering two stores and two dates. The app accepted the CSV and returned the expected total sales (7,000), average per store-week (1,750), two stores, leading store (Store 2, 4,500), and peak week (12 Feb 2010, 4,000). Charts and the filtered export control rendered. This confirms the tested workflow, not exhaustive input or export testing.

## Key Features
- CSV upload with required-column, date and numeric validation.
- Interactive store and date-range filters.
- Dynamic KPI cards, weekly sales trends and store comparisons.
- Holiday versus non-holiday average sales analysis.
- Automatic identification of the highest-selling store and peak sales week.
- Interactive sales table and filtered CSV export.

## 📸 Project Screenshots

### 1. Dashboard Interface

![Dashboard Interface](Screenshot%202026-12-04%20110410.png)

### 2. Sales KPIs and Weekly Trends

![Sales KPIs](Screenshot%202026-12-04%20110457.png)

### 3. Store-wise Sales Performance

![Store Performance](Screenshot%202026-12-04%20110508.png)

### 4. Holiday vs Non-Holiday Sales

![Holiday Analysis](Screenshot%202026-12-04%20110523.png)

### 5. Sales Highlights and Data Export

![Sales Highlights](Screenshot%202026-12-04%20110535.png)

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
├── Screenshot 2026-12-04 110410.png
├── Screenshot 2026-12-04 110457.png
├── Screenshot 2026-12-04 110508.png
├── Screenshot 2026-12-04 110523.png
└── Screenshot 2026-12-04 110535.png
```

## Limitations and Future Improvements
This is descriptive historical analytics, not a forecasting model. Results depend on the uploaded data and selected filters. Check duplicate store-week rows before analysis. Future improvements include year-over-year comparisons, duplicate detection and additional retail KPIs.

## Author
Mahesh S
