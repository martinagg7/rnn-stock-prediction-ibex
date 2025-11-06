"""
download_ibex.py

Downloads historical data for the IBEX 35 (^IBEX) from Yahoo Finance
and saves it as CSV inside 'data/raw/'.

Format matches the stock CSVs:
- Unadjusted prices (as seen on Yahoo Finance)
- Adjusted close prices
"""

import os
import yfinance as yf
import pandas as pd

# === Parameters ===
TICKERS = {
    "^IBEX": "ibex_history.csv"
}

# 2010–2025
START = "2009-12-31"
END = "2025-11-02"
INTERVAL = "1d"


def download_history(ticker, start=START, end=END, interval=INTERVAL):
    """
    Download full historical data from Yahoo Finance (unadjusted),
    including adjusted close, and fill placeholders for dividends/splits.
    """
    print(f"→ Downloading {ticker} ...")

    t = yf.Ticker(ticker)
    df = t.history(start=start, end=end, interval=interval, auto_adjust=False, actions=True)
    df.reset_index(inplace=True)

    for col in ["Open", "High", "Low", "Close", "Adj Close"]:
        df[col] = df[col].round(2)

    df["Volume"] = df["Volume"].astype(int)

    df = df[["Date", "Open", "High", "Low", "Close", "Adj Close", "Volume"]]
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

    print("\n All IBEX data successfully downloaded and saved in 'data/raw/'")
