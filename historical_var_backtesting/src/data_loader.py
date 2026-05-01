import pandas as pd
import numpy as np
import yfinance as yf

TICKERS = {
    "SP500": "^GSPC",
    "WTI": "CL=F",
    "Gold": "GC=F",
    "10Y": "ZN=F",
}


def download_prices(start="2005-01-01"):
    data = {}

    for name, ticker in TICKERS.items():
        df = yf.download(ticker, start=start, auto_adjust=True, progress=False)

        if df.empty:
            raise ValueError(f"No data returned for {name} ({ticker})")

        # Ensure we always get a 1D array using NumPy
        series = df["Close"].dropna()
        arr = np.asarray(series).reshape(-1)

        data[name] = pd.Series(arr, index=series.index, name=name)

    prices = pd.DataFrame(data)

    # Sort index just in case (good practice for time series)
    prices = prices.sort_index()

    return prices


def validate_prices(prices):
    report = {}

    for col in prices.columns:
        s = prices[col].dropna()

        # Only compute log returns on valid (positive) prices
        valid = s[s > 0]
        rets = np.log(valid).diff().dropna()

        report[col] = {
            "rows": int(len(s)),
            "start": str(s.index.min().date()),
            "end": str(s.index.max().date()),
            "missing": int(s.isna().sum()),
            "duplicates": int(s.index.duplicated().sum()),
            "non_positive_values": int((s <= 0).sum()),
            "max_abs_return": float(rets.abs().max()) if not rets.empty else np.nan,
        }

    return pd.DataFrame(report).T


def to_log_returns(prices):
    """
    Compute log returns safely.
    Filters out non-positive prices to avoid log() issues.
    """
    prices = prices.where(prices > 0)  # remove invalid values (<= 0)
    log_returns = np.log(prices).diff()

    return log_returns.dropna(how="all")


def to_simple_returns(prices):
    """
    Alternative: simple returns (more robust for mixed assets like commodities)
    """
    return prices.pct_change().dropna(how="all")