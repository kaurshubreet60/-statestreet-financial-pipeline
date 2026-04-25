import yfinance as yf
import pandas as pd
from google.cloud import bigquery
import os

# Configuration
PROJECT_ID = "redsox-analytics-pipeline"
DATASET_ID = "financial_reference_data"

# 20 major companies across different sectors
TICKERS = [
    "AAPL", "MSFT", "GOOGL", "AMZN", "JPM",
    "BAC", "GS", "MS", "BLK", "WFC",
    "JNJ", "PFE", "UNH", "CVX", "XOM",
    "BRK-B", "V", "MA", "TSLA", "NVDA"
]

client = bigquery.Client(project=PROJECT_ID)

def create_dataset():
    dataset_ref = f"{PROJECT_ID}.{DATASET_ID}"
    try:
        client.get_dataset(dataset_ref)
        print(f"Dataset {DATASET_ID} already exists")
    except Exception:
        dataset = bigquery.Dataset(dataset_ref)
        dataset.location = "US"
        client.create_dataset(dataset)
        print(f"Created dataset {DATASET_ID}")

def get_pricing_data():
    print("Fetching pricing data...")
    records = []
    for ticker in TICKERS:
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(period="1mo")
            for date, row in hist.iterrows():
                records.append({
                    "ticker": ticker,
                    "date": str(date.date()),
                    "open_price": round(float(row["Open"]), 2),
                    "close_price": round(float(row["Close"]), 2),
                    "high_price": round(float(row["High"]), 2),
                    "low_price": round(float(row["Low"]), 2),
                    "volume": int(row["Volume"]),
                    "price_change": round(float(row["Close"] - row["Open"]), 2),
                    "price_change_pct": round(float((row["Close"] - row["Open"]) / row["Open"] * 100), 2)
                })
        except Exception as e:
            print(f"Error fetching {ticker}: {e}")
    df = pd.DataFrame(records)
    print(f"  Pricing data: {len(df)} rows")
    return df

def get_esg_data():
    print("Fetching ESG data...")
    records = []
    for ticker in TICKERS:
        try:
            stock = yf.Ticker(ticker)
            info = stock.info
            records.append({
                "ticker": ticker,
                "company_name": info.get("longName", None),
                "sector": info.get("sector", None),
                "industry": info.get("industry", None),
                "market_cap": info.get("marketCap", None),
                "esg_score": info.get("esgScores", {}).get("totalEsg", None) if info.get("esgScores") else None,
                "environment_score": info.get("esgScores", {}).get("environmentScore", None) if info.get("esgScores") else None,
                "social_score": info.get("esgScores", {}).get("socialScore", None) if info.get("esgScores") else None,
                "governance_score": info.get("esgScores", {}).get("governanceScore", None) if info.get("esgScores") else None,
                "country": info.get("country", None),
                "employees": info.get("fullTimeEmployees", None),
                "pe_ratio": info.get("trailingPE", None),
                "dividend_yield": info.get("dividendYield", None)
            })
        except Exception as e:
            print(f"Error fetching ESG for {ticker}: {e}")
    df = pd.DataFrame(records)
    print(f"  ESG/Reference data: {len(df)} rows")
    return df

def upload_table(df, table_name):
    table_ref = f"{PROJECT_ID}.{DATASET_ID}.{table_name}"
    job_config = bigquery.LoadJobConfig(
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
        autodetect=True
    )
    job = client.load_table_from_dataframe(df, table_ref, job_config=job_config)
    job.result()
    print(f"  Uploaded {table_name} successfully")

if __name__ == "__main__":
    print("Starting Financial Reference Data Pipeline...\n")
    create_dataset()
    print()
    pricing_df = get_pricing_data()
    upload_table(pricing_df, "pricing_data")
    print()
    esg_df = get_esg_data()
    upload_table(esg_df, "esg_reference_data")
    print()
    print("Pipeline complete. All tables loaded to BigQuery.")