import numpy as np
import pandas as pd

def historical_var(returns, window=250, confidence=0.99):
    alpha = 1 - confidence
    return returns.rolling(window).apply(lambda x: np.percentile(x, alpha * 100), raw=True)

def expected_shortfall(returns, window=250, confidence=0.99):
    alpha = 1 - confidence
    def es(x):
        cutoff = np.percentile(x, alpha * 100)
        tail = x[x <= cutoff]
        return tail.mean() if len(tail) else cutoff
    return returns.rolling(window).apply(es, raw=True)

def filtered_hs_var(returns, window=250, confidence=0.99, lambda_decay=0.94):
    ewma_var = returns.ewm(alpha=1 - lambda_decay).var()
    ewma_vol = np.sqrt(ewma_var)
    standardized = returns / ewma_vol
    alpha = 1 - confidence
    out = pd.Series(index=returns.index, dtype=float)
    for i in range(window, len(returns)):
        std_window = standardized.iloc[i-window:i].dropna()
        if len(std_window) < 10 or pd.isna(ewma_vol.iloc[i]):
            continue
        out.iloc[i] = np.percentile(std_window * ewma_vol.iloc[i], alpha * 100)
    return out
