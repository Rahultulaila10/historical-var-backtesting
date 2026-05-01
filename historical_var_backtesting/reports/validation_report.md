# Validation Report

## Methodology
Historical VaR is computed on a rolling 250-day window at 99% confidence. Backtests include Kupiec POF, Christoffersen independence, and Basel traffic light classification.

## Data Validation
- Public Yahoo Finance proxies used for demonstration.
- Data quality checks: missing values, duplicates, max daily return magnitude.

## Limitations
- Proxy series are not the same as CME settlement prices.
- Results are methodological, not production risk numbers.
