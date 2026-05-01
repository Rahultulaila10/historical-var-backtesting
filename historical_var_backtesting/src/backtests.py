import numpy as np
import pandas as pd
from scipy import stats

def breaches(returns, var_series):
    aligned = pd.concat([returns, var_series], axis=1).dropna()
    aligned.columns = ["returns", "var"]
    return (aligned["returns"] < aligned["var"]).astype(int), aligned

def kupiec_pof_test(breach_series, confidence=0.99):
    b = breach_series.astype(int).dropna()
    n = len(b)
    x = int(b.sum())
    p = 1 - confidence
    phat = x / n if n else np.nan
    if n == 0 or phat in (0, 1):
        return {"observations": n, "breaches": x, "expected_breaches": n * p, "breach_rate": phat, "LR_statistic": np.nan, "p_value": np.nan, "reject_H0_at_5pct": False}
    lr = -2 * (((n - x) * np.log(1 - p) + x * np.log(p)) - ((n - x) * np.log(1 - phat) + x * np.log(phat)))
    pv = 1 - stats.chi2.cdf(lr, df=1)
    return {"observations": n, "breaches": x, "expected_breaches": n * p, "breach_rate": phat, "LR_statistic": float(lr), "p_value": float(pv), "reject_H0_at_5pct": bool(pv < 0.05)}

def christoffersen_independence_test(breach_series):
    b = breach_series.astype(int).dropna().values
    if len(b) < 2:
        return {"LR_statistic": np.nan, "p_value": np.nan, "reject_H0_at_5pct": False}
    n00 = n01 = n10 = n11 = 0
    for i in range(1, len(b)):
        prev, curr = b[i-1], b[i]
        if prev == 0 and curr == 0: n00 += 1
        elif prev == 0 and curr == 1: n01 += 1
        elif prev == 1 and curr == 0: n10 += 1
        else: n11 += 1
    den0 = n00 + n01
    den1 = n10 + n11
    if den0 == 0 or den1 == 0:
        return {"LR_statistic": np.nan, "p_value": np.nan, "reject_H0_at_5pct": False}
    pi01 = n01 / den0
    pi11 = n11 / den1
    pi = (n01 + n11) / (n00 + n01 + n10 + n11)
    if any(v in (0, 1) for v in [pi, pi01, pi11]):
        return {"LR_statistic": np.nan, "p_value": np.nan, "reject_H0_at_5pct": False}
    lr = -2 * np.log((((1 - pi) ** (n00 + n10)) * (pi ** (n01 + n11))) / ((((1 - pi01) ** n00) * (pi01 ** n01)) * (((1 - pi11) ** n10) * (pi11 ** n11))))
    pv = 1 - stats.chi2.cdf(lr, df=1)
    return {"LR_statistic": float(lr), "p_value": float(pv), "reject_H0_at_5pct": bool(pv < 0.05)}

def basel_traffic_light(breaches_count):
    if breaches_count <= 4:
        return "GREEN"
    if breaches_count <= 9:
        return "YELLOW"
    return "RED"