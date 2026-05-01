# Historical VaR Backtesting Framework

A CME-focused risk-validation project that computes 1-day 99% Historical VaR, compares it with Filtered Historical Simulation, and backtests both using standard regulatory tests.

## Scope
- Assets: S&P 500 proxy, WTI crude, gold, 10Y Treasury proxy.
- Methods: Historical VaR, Expected Shortfall, Filtered Historical Simulation.
- Validation: Kupiec POF, Christoffersen independence, Basel traffic light.
- Stress windows: GFC and COVID crash periods.

## Run
1. Install dependencies from `requirements.txt`.
2. Run `python -m src.main` or open notebooks in `notebooks/`.
3. Review outputs in `reports/`.

## Notes
This project uses public Yahoo Finance proxies for demonstration. In production, CME settlement data should be used.
