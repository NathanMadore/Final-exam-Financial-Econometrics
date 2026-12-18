"""Download the S&P 500 index (^GSPC) daily history from Yahoo Finance for Problem 2.

Run once from the repository root:   python code/download_gspc.py

The file is saved to data/raw/gspc_daily.csv and the notebook reads that file, so the results do not
change when Yahoo adds new days. The sample end is fixed: END is exclusive, so the last day kept is the
last complete trading day before the download (no partial intraday row for the current day).
"""
from pathlib import Path

import pandas as pd
import yfinance as yf

TICKER = "^GSPC"
START = "1927-01-01"   # before Yahoo's first ^GSPC date (late 1927), so the full history is returned
END = "2026-12-16"     # exclusive: last day kept is 2026-12-15
OUT = Path(__file__).resolve().parent.parent / "data" / "raw" / "gspc_daily.csv"


def main():
    px = yf.Ticker(TICKER).history(start=START, end=END, interval="1d", auto_adjust=False, actions=False)
    if px.empty:
        raise RuntimeError("Yahoo Finance returned no data: check the connection and retry.")
    px.index = pd.to_datetime(px.index.date)   # drop the time zone, keep the trading date
    px.index.name = "Date"
    px = px[["Open", "High", "Low", "Close", "Adj Close", "Volume"]]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    px.to_csv(OUT)
    print(f"Saved {len(px):,} days, {px.index[0].date()} to {px.index[-1].date()}, to {OUT}")
    print(f"Adj Close equals Close on {(px['Adj Close'] - px['Close']).abs().lt(1e-8).mean():.1%} of days")


if __name__ == "__main__":
    main()
