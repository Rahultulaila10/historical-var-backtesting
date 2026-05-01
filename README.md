[cite: 1]

---

## 📊 Methodology & Results
The framework tests the hypothesis that standard Historical Simulation often underestimates "fat-tail" risks in commodity markets like WTI.

**Recent Backtest Summary (250-day window):**
| Asset | Actual Breaches | Expected | p-value | Status |
| :--- | :--- | :--- | :--- | :--- |
| **SP500** | 2 | 2.5 | 0.78 | **GREEN** |
| **WTI** | 8 | 2.5 | 0.02 | **RED** |

*Note: The "RED" status for WTI highlights the need for volatility-adjusted models (EWMA/GARCH) in the energy sector[cite: 1].*

---

## 💡 Industry Note
This project uses public proxies for demonstration purposes. In a production environment (such as **CME Group** operations), this engine is designed to be integrated with **CME Settlement Data** and **SPAN margin methodologies** for real-time risk monitoring[cite: 1].

---

### Pro-Tips for your GitHub:
1.  **Add a "Results" Screenshot:** If you have a chart from your Jupyter Notebook showing VaR breaches, save it as an image and embed it in the README. Recruiters love visuals.
2.  **The License:** Even for a personal project, adding an **MIT License** file makes it look like a professional open-source contribution.
3.  **The "Why":** In your LinkedIn post or README, emphasize that you chose **WTI and 10Y Treasuries** specifically because they are the "bread and butter" of CME's daily volume[cite: 1].

**Does this structure feel like something you'd be proud to show a consultant teamTo make your `README.md` professional enough for a **CME Group** recruiter, you need to move away from a "wall of text" and toward a structured "Technical Documentation" style. Since you are applying for a **Consultancy** role, the readability and organization of your documentation are just as important as the code itself.

Here is a template you can copy and paste into your `README.md` file on GitHub.

---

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
