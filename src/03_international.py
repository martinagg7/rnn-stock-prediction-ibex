"""
download_international.py

Downloads historical index data for BBVA (IPC Mexico ^MXX) and Santander (Bovespa Brazil ^BVSP)
from Yahoo Finance and saves the files as CSVs inside 'data/raw/'.

If the folder does not exist, it will be created automatically.
"""

import os
import yfinance as yf
import pandas as pd

# === Parameters ===
TICKERS = {
    "^MXX": "bbva_mx_ipc_history.csv",  # IPC México for BBVA
    "^BVSP": "santander_br_bovespa_history.csv"  # Bovespa Brasil for Santander
}
# 2010-2025
START = "2009-12-31"
END = "2025-11-02"
INTERVAL = "1d"

# === Function to download and format data ===
def download_history(ticker, start=START, end=END, interval=INTERVAL):
    """Download and format historical index data from Yahoo Finance."""
    t = yf.Ticker(ticker)
    df = t.history(start=start, end=end, interval=interval, actions=False)

    # Standardize column names
    columns = {
        "Open": "Open",
        "High": "High",
        "Low": "Low",
        "Close": "Close",
        "Volume": "Volume"
    }
    df.rename(columns=columns, inplace=True)

    # Reset index and rename Date column
    df.reset_index(inplace=True)
    df.rename(columns={"Date": "Date"}, inplace=True)

    # Round numeric values to 2 decimals
    for col in ["Open", "High", "Low", "Close"]:
        df[col] = df[col].round(2)

    # Format volume as integer with no separators
    df["Volume"] = df["Volume"].astype(int)

    # Reorder columns
    df = df[["Date", "Open", "High", "Low", "Close", "Volume"]]

    return df


# === Main execution ===
if __name__ == "__main__":
    # Build path to raw data folder
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # go up one level from /src
    data_dir = os.path.join(base_dir, "data", "raw")

    # Create the folder if it doesn't exist
    os.makedirs(data_dir, exist_ok=True)

    # Download and save each ticker
    for ticker, filename in TICKERS.items():
        print(f"Downloading data for {ticker} ...")
        df = download_history(ticker)
        save_path = os.path.join(data_dir, filename)
        df.to_csv(save_path, index=False, encoding="utf-8-sig")
        print(f"Saved → {save_path}")

    print("\n All international data successfully downloaded and saved in 'data/raw/'")