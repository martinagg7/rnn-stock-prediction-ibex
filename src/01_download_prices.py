"""
01_download_prices.py
---------------------
Downloads full daily price data (Open, High, Low, Close, Adj Close, Volume)
for BBVA and Santander from Yahoo Finance and saves each dataset as a CSV file.
"""

# ===============================================================
# 1. Import libraries
# ===============================================================
import yfinance as yf
import pandas as pd
import os

# ===============================================================
# 2. Parameters
# ===============================================================
START_DATE = "2010-01-01"
END_DATE = "2025-10-31"

TICKERS = {
    "BBVA": "BBVA.MC",
    "SANTANDER": "SAN.MC"
}

# Define the base path dynamically (project root)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data", "raw")
os.makedirs(DATA_DIR, exist_ok=True)

# ===============================================================
# 3. Download data
# ===============================================================
for name, ticker in TICKERS.items():
    print(f"Downloading {name} ({ticker}) from {START_DATE} to {END_DATE}...")

    df = yf.download(
        ticker,
        start=START_DATE,
        end=END_DATE,
        progress=False,
        auto_adjust=False
    )

    # --- Handle possible MultiIndex or ticker-level columns ---
    # If columns are MultiIndex (like ('BBVA.MC', 'Open')), keep only the second level
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = [col[-1] for col in df.columns]

    # If columns still have only the ticker name repeated (like ['BBVA.MC', 'BBVA.MC', ...]),
    # assign standard price column names manually
    if len(set(df.columns)) == 1 and list(set(df.columns))[0] == ticker:
        df.columns = ["Open", "High", "Low", "Close", "Adj Close", "Volume"]

    # Double-check: if column names are the six we expect, continue
    expected_cols = ["Open", "High", "Low", "Close", "Adj Close", "Volume"]
    if not all(col in df.columns for col in expected_cols):
        print(f"Warning: unexpected column names for {ticker}: {df.columns.tolist()}")

    df = df[expected_cols]
    df.index.name = "Date"

    # --- Save to CSV ---
    output_path = os.path.join(DATA_DIR, f"{name}_prices.csv")
    df.to_csv(output_path, index=True)
    print(f"Saved {name} data to: {output_path} ({len(df)} rows)")
    print(f"Date range: {df.index.min().date()} → {df.index.max().date()}")

# ===============================================================
# 4. Quick check
# ===============================================================
sample_path = os.path.join(DATA_DIR, "BBVA_prices.csv")
if os.path.exists(sample_path):
    # Read CSV safely using the first column as index
    sample = pd.read_csv(sample_path, parse_dates=True, index_col=0)
    print("=== BBVA sample preview ===")
    print(sample.head())
    print("Columns:", list(sample.columns))
