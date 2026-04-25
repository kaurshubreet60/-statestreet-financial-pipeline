# -statestreet-financial-pipeline
# State Street Financial Reference Data Pipeline

A cloud data engineering project built on Google Cloud Platform (GCP)
analyzing pricing, ESG, and reference data for 20 major financial companies
— directly aligned with State Street's Data Services business.

## Architecture
Yahoo Finance API → Python ETL → BigQuery (financial_reference_data) → 
dbt Models → BigQuery (financial_transformed) → Looker Studio Dashboard

## Tools and Technologies
- Python (Pandas, yfinance, google-cloud-bigquery)
- Google Cloud Platform / BigQuery
- dbt Core with BigQuery adapter
- Looker Studio
- SQL
- GitHub

## Data Source
Yahoo Finance public API
20 major companies across financial services, technology, and healthcare sectors
Including JPMorgan, Goldman Sachs, BlackRock, Apple, Microsoft, and more

## Tables Loaded
- pricing_data: 30 days of daily stock pricing for 20 companies
- esg_reference_data: ESG scores, sector, industry, and company reference data

## dbt Models
- pricing_analysis: Daily price movements with anomaly flags and quality checks
- esg_reference: ESG risk ratings and reference data completeness tracking
- data_quality_monitor: Cross table data quality monitoring with health scores

## Dashboard
Built in Looker Studio with 3 pages:
1. Stock Pricing Reference Data (price trends and movement analysis)
2. ESG and Reference Data (ESG risk ratings and completeness tracking)
3. Data Quality Monitoring (anomaly detection and data health scoring)

## Key Features
- Automated anomaly detection flagging price movements over 20 percent
- ESG risk rating system classifying companies as High Medium or Low risk
- Reference data completeness tracking identifying missing fields
- Data health scoring across all 20 tickers
- End to end pipeline from raw API data to business ready dashboard

## How to Run
1. Clone this repository
2. Set up a GCP project and enable BigQuery
3. Run pip install yfinance pandas google-cloud-bigquery
4. Run python3 pipeline.py to load data into BigQuery
5. Run dbt run inside the financial_pipeline folder to build models
6. Connect Looker Studio to financial_transformed dataset