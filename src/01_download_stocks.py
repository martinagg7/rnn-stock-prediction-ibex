"""
download_stocks.py

Downloads historical stock data for BBVA (BBVA.MC) and Banco Santander (SAN.MC)
from Yahoo Finance and saves the files as CSVs inside 'data/raw/'.

Now configured to download:
- Unadjusted prices (as seen on Yahoo Finance web)
- Adjusted close prices
- Dividends
- Stock splits
"""

import os
import yfinance as yf
import pandas as pd

# === Parameters ===
TICKERS = {
    "BBVA.MC": "bbva_history.csv",
    "SAN.MC": "santander_history.csv"
}
# 2010–2025
START = "2009-12-31"
END = "2025-11-02"
INTERVAL = "1d"


def download_history(ticker, start=START, end=END, interval=INTERVAL):
    """
    Download full historical stock data from Yahoo Finance (unadjusted),
    including adjusted close, dividends, and stock splits.
    """
    print(f"→ Downloading {ticker} ...")

   
    t = yf.Ticker(ticker)
    df = t.history(start=start, end=end, interval=interval, auto_adjust=False, actions=True)
    df.reset_index(inplace=True)

    for col in ["Open", "High", "Low", "Close", "Adj Close"]:
        df[col] = df[col].round(2)


    df["Volume"] = df["Volume"].astype(int)

   
    df["Dividends"] = df["Dividends"].fillna(0)
    df["Stock Splits"] = df["Stock Splits"].fillna(0)

    df = df[["Date", "Open", "High", "Low", "Close", "Adj Close", "Volume", "Dividends", "Stock Splits"]]
    df.columns = [c.strip() for c in df.columns]

    return df


if __name__ == "__main__":

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  
    data_dir = os.path.join(base_dir, "data", "raw")
    os.makedirs(data_dir, exist_ok=True)

    for ticker, filename in TICKERS.items():
        df = download_history(ticker)

        save_path = os.path.join(data_dir, filename)
        df.to_csv(save_path, index=False, encoding="utf-8-sig")

        print(f"✓ Saved → {save_path}")

    print("\n All data successfully downloaded and saved in 'data/raw/'")
