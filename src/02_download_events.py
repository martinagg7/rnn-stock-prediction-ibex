"""
download_events.py
------------------
Downloads dividends and earnings dates for BBVA and Santander
from Yahoo Finance and saves them as CSV files.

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
TICKERS = {
    "BBVA": "BBVA.MC",
    "SANTANDER": "SAN.MC"
}

DATA_DIR = os.path.join("..", "data", "raw")
os.makedirs(DATA_DIR, exist_ok=True)

# ===============================================================
# 3. Download dividends and earnings dates
# ===============================================================
for name, ticker in TICKERS.items():
    print(f"Downloading events for {name} ({ticker})...")
    stock = yf.Ticker(ticker)

    # --- Dividends ---
    dividends = stock.dividends
    if not dividends.empty:
        dividends = dividends.reset_index()
        dividends.columns = ["Date", "Dividend"]
        div_path = os.path.join(DATA_DIR, f"{name}_dividends.csv")
        dividends.to_csv(div_path, index=False)
        print(f"Saved dividends to {div_path} ({len(dividends)} rows)")
    else:
        print("No dividend data found.")

    # --- Earnings Dates ---
    try:
        earnings = stock.earnings_dates
        if earnings is not None and not earnings.empty:
            earnings = earnings.reset_index()
            earnings.columns = ["Date", "Earnings"]
            earn_path = os.path.join(DATA_DIR, f"{name}_earnings_dates.csv")
            earnings.to_csv(earn_path, index=False)
            print(f"Saved earnings dates to {earn_path} ({len(earnings)} rows)")
        else:
            print("No earnings dates data found.")
    except Exception as e:
        print(f"Could not download earnings dates for {name}: {e}")

print("Download completed.")
