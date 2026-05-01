# Historical Value at Risk (VaR) Backtesting Framework

![Python](https://img.shields.io/badge/python-3.9+-blue.svg) ![License](https://img.shields.io/badge/license-MIT-green.svg) ![Finance](https://img.shields.io/badge/focus-Quantitative%20Risk-gold.svg)

## 📌 Project Overview
This framework provides a rigorous backtesting suite for **1-day 99% Value at Risk (VaR)** and **Expected Shortfall (ES)** models[cite: 1]. Developed with a focus on assets central to the **CME Group** ecosystem, the project evaluates how standard risk models perform across different asset classes during periods of high volatility[cite: 1].

### Key Assets Covered:
*   **Equities:** S&P 500 (SPY)[cite: 1]
*   **Commodities:** WTI Crude Oil (CL=F) and Gold (GC=F)[cite: 1]
*   **Fixed Income:** 10-Year Treasury Note Proxy[cite: 1]

---

## 🛠 Features
*   **Multi-Model Implementation:** Compare standard **Historical Simulation** against **Filtered Historical Simulation (FHS)** and **EWMA-based volatility scaling**[cite: 1].
*   **Statistical Backtesting:** Rigorous validation using the **Kupiec POF Test** (frequency) and **Christoffersen Independence Test** (clustering)[cite: 1].
*   **Regulatory Alignment:** Results are mapped to the **Basel Traffic Light System** (Green/Yellow/Red) to determine model adequacy[cite: 1].
*   **Stress Testing:** Dedicated modules to analyze model performance during the **2008 Global Financial Crisis** and the **2020 COVID-19 Market Crash**[cite: 1].

---

## 📂 Project Structure
```text
historical-var-backtesting/
├── data/               # Automated data ingestion via Yahoo Finance
├── notebooks/          # Step-by-step analysis & visualization
├── reports/            # Generated validation reports and tables
├── src/                # Core logic (VaR models, backtests, data loading)
├── tests/              # Unit tests for statistical functions
└── requirements.txt    # Environment dependencies
