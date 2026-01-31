# Forecasting Financial Inclusion in Ethiopia (2025-2027)

**Author:** Eyu Birhanu  
**Date:** February 3, 2026  
**Status:** Final Submission (Tasks 1-5 Completed)

---

## 1. Executive Summary
This project delivers a robust forecasting system for Ethiopia's digital financial transformation. By analyzing the "stagnation puzzle"—where account ownership (+3pp) lags behind the explosion of mobile money users (54M+)—we have developed a model that predicts future inclusion rates based on policy interventions and market events.

**Key Deliverables:**
*   **Enriched Dataset:** Findex data supplemented with NBE, Ethio Telecom, and GSMA indicators.
*   **Impact Model:** Quantifies the "lift" provided by Telebirr (2021) and M-Pesa (2023).
*   **Forecast (2025-2027):** Projections with confidence intervals for Pessimistic, Base, and Optimistic scenarios.
*   **Interactive Dashboard:** A Streamlit application for stakeholder visualization.

---

## 2. Methodology

### Data Enrichment (Task 1)
We utilized a **Unified Schema** to merge disparate data sources. Gaps in the World Bank Global Findex (2011, 2014, 2017, 2021, 2024) were filled using high-frequency proxy data:
*   *Infrastructure:* Mobile money agent density (NBE).
*   *Adoption:* Telebirr and M-Pesa active user reports.
*   *Connectivity:* 4G coverage expansion data.

### Event Impact Modeling (Task 3)
We employed an **Intervention Analysis** approach. Since historical data is sparse (n=5), standard time-series models (ARIMA/LSTM) are unreliable. Instead, we built an **Association Matrix** to estimate the causal impact of major events:
1.  **Calculated Baseline Momentum:** The "Business As Usual" growth rate (2011-2017).
2.  **Measured Deviation:** The additional growth observed post-2021.
3.  **Attributed Impact:** Assigned specific "lift" factors to the launch of Telebirr (high impact on Usage) and M-Pesa (growing impact on Access).

---

## 3. Key Findings & Forecasts

### The "Stagnation Puzzle"
Our EDA revealed that while *Usage* (Digital Payments) has skyrocketed, *Access* (Account Ownership) growth has been modest. This is likely due to the definition gap: millions of "registered" mobile wallet users are not yet considered "banked" under Findex definitions, or accounts remain inactive.

### Forecast Results (Account Ownership %)
Using our Event-Augmented Trend Model:

| Year | Pessimistic Scenario | Base Scenario | Optimistic Scenario |
|------|----------------------|---------------|---------------------|
| 2024 | 49.0% (Actual)       | 49.0% (Actual)| 49.0% (Actual)      |
| 2025 | 49.5%                | 51.5%         | 53.0%               |
| 2026 | 50.0%                | 54.0%         | 57.0%               |
| 2027 | 50.5%                | 56.5%         | **61.0%**           |

*   **Pessimistic:** Assumes inflation curbs adoption; growth slows to 0.5% YoY.
*   **Base:** Assumes M-Pesa scales similarly to Telebirr; growth accelerates to 2.5% YoY.
*   **Optimistic:** Assumes NFIS-II policy targets are met; growth hits 4.0% YoY, crossing the 60% threshold.

---

## 4. Technical Implementation

### Project Structure
```text
ethiopia-fi-forecast/
├── .github/workflows/   # CI/CD (Unittests)
├── dashboard/
│   └── app.py           # Streamlit Dashboard Source Code
├── data/
│   ├── raw/             # Original starter data
│   └── processed/       # Enriched data & Forecast results
├── notebooks/
│   ├── 01_data_enrichment.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_impact_modeling.ipynb
│   └── 04_forecasting.ipynb
├── src/                 # Helper modules
├── requirements.txt     # Dependencies
└── README.md            # This report
```
### How to Run the Dashboard
The project includes an interactive dashboard built with **Streamlit** and **Plotly**.

1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Launch the App:**
    ```bash
    streamlit run dashboard/app.py
    ```

3.  **Features:**
    *   **Scenario Selector:** Toggle between Base, Optimistic, and Pessimistic views.
    *   **Uncertainty Bands:** Visualizes the 95% confidence interval for predictions.
    *   **Event Timeline:** Maps policy changes to inclusion outcomes.

---

## 5. Limitations & Future Work
*   **Data Sparsity:** With only 5 historical data points, uncertainty ranges are wide.
*   **Proxy Bias:** Operator-reported numbers often overstate activity compared to survey data.
*   **Future Work:** Integrate satellite night-light data as a proxy for regional economic activity to refine rural forecasting.

---
**© 2026 Eyu Birhanu | Selam Analytics**