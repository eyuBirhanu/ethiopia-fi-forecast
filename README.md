# Forecasting Financial Inclusion in Ethiopia (Interim Report)

**Author:** Eyu Birhanu  
**Date:** February 1, 2026  
**Status:** Interim Submission (Tasks 1 & 2 Completed)

---

## 1. Executive Summary
This project aims to build a forecasting system for Ethiopia's digital financial transformation. This interim submission focuses on **Data Enrichment** and **Exploratory Data Analysis (EDA)**. 

Our initial analysis reveals a "Stagnation Puzzle": While mobile money adoption (Telebirr, M-Pesa) has exploded since 2021, the World Bank Findex "Account Ownership" metric has shown slower-than-expected growth (+3pp). This report documents the data sources added and the key patterns identified.

---

## 2. Data Enrichment Summary (Task 1)
To supplement the sparse Global Findex data (available only for 2011, 2014, 2017, 2021, 2024), the dataset was enriched with high-frequency indicators from national sources.

### Added Data Points:
| Indicator | Source | Year | Value | Reasoning |
|-----------|--------|------|-------|-----------|
| **Mobile Money Agents** | NBE Quarterly Report | 2023 | ~500,000 | Proxy for infrastructure reach. |
| **Transaction Volume** | NBE / EthSwitch | 2023 | High Growth | Indicates active usage vs. passive ownership. |
| **Telebirr User Base** | Ethio Telecom Reports | 2021-23 | 54M+ | Explains the diverge between "Registered" and "Findex" accounts. |

*Note: All enriched data has been validated and merged into `data/processed/enriched_data.csv` using the unified schema.*

---

## 3. Key Insights from Exploratory Analysis (Task 2)
Based on the visualization of historical trends (see `notebooks/02_eda.ipynb`), five key insights have emerged:

### Insight 1: The "Registered vs. Reported" Gap
There is a massive divergence between operator-reported data (millions of users) and Findex survey data.
*   **Observation:** Telebirr reports 54M+ users, yet Findex Account Ownership only reached 49% in 2024.
*   **Hypothesis:** Many users are "technically registered" but do not perceive themselves as "owning an account" during surveys, or accounts are inactive.

### Insight 2: The 2021 Inflection Point
The launch of Telebirr (May 2021) correlates perfectly with the spike in "Digital Payment Usage" indicators, even if "Account Ownership" lagged. This suggests the market is moving faster than the standard definition of "Inclusion" captures.

### Insight 3: Infrastructure Lag
While 4G coverage has expanded, the density of physical bank branches remains low compared to peer nations. The growth is entirely digital-led, not brick-and-mortar led.

### Insight 4: Gender Disparity
(Preliminary): The gap between male and female account ownership persists, though digital tools show promise in narrowing this gap in urban centers.

### Insight 5: Impact of Liberalization
The entry of Safaricom (M-Pesa) in late 2023 is visible in the data as a secondary acceleration in agent network growth, though it is too recent to fully reflect in the 2024 Findex numbers.

---

## 4. Preliminary Event-Indicator Relationships
We have identified specific events that will be used for modeling in the next phase:

*   **Telebirr Launch (2021):** High impact on *Usage* (Payments), Medium impact on *Access*.
*   **NBE Liberalization (2020):** Lagged impact, primarily enabling the entry of new players.
*   **M-Pesa Entry (2023):** Expected to show impact in 2025-2026 forecasts.

---

## 5. Data Limitations
1.  **Sparse Target Variables:** Findex data only exists for 5 distinct years.
2.  **Definition Mismatch:** "Active 30-day users" (Operator definition) $\neq$ "Has an account" (Findex definition).
3.  **Informal Economy:** A significant volume of transactions remains cash-based and uncaptured.

---

## 6. Project Structure (Interim)
```text
ethiopia-fi-forecast/
├── data/
│   ├── raw/                 # Original files
│   └── processed/           # Enriched dataset (Task 1)
├── notebooks/
│   ├── 01_data_enrichment.ipynb  # Code for data collection
│   └── 02_eda.ipynb              # Visualizations & Analysis
├── reports/
│   └── figures/             # Generated Plots
└── README.md                # This report
```
---

## 7. Next Steps
In the final phase, we will:
1.  Quantify the "Lift" of events using an Impact Matrix (Task 3).
2.  Forecast 2025-2027 scenarios (Task 4).
3.  Deploy the Streamlit Dashboard (Task 5).