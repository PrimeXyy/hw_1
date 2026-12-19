# EV Charging vs. Gasoline: Cost, Time, and Convenience

> A data analysis project comparing electric vehicles (EVs) and gasoline-powered cars on monthly running cost, refueling/charging time, and everyday convenience—helping drivers and fleet managers make practical, evidence-based decisions.

## Demo Link

- **Repository:** [https://github.com/PrimeXyy/hw_1](https://github.com/PrimeXyy/hw_1)
- **Live Demo / Dashboard:** _TBD — to be added once visual comparisons are published_
- **Report / Slide Deck:** _TBD — to be added in the final presentation stage_

## Table of Contents

- [Demo Link](#demo-link)
- [Business Understanding](#business-understanding)
- [Data Understanding](#data-understanding)
- [Screenshots of Visualizations/Results](#screenshots-of-visualizationsresults)
- [Technologies](#technologies)
- [Setup](#setup)
- [Approach](#approach)
- [Status](#status)
- [Credits](#credits)

## Business Understanding

- **Core Questions:**
  - *“Which is cheaper to run per month—an EV or a gas car?”*
  - *“Why do some drivers spend more time refueling or waiting to charge on long trips?”*
- **Objectives & Goals:**
  - Compare EV and gasoline operating costs side by side on a standardized **cost per kilometer** basis in a single currency.
  - Quantify **peak vs. off-peak** charging savings for home EV charging compared with faster public charging rates.
  - Compare total **time spent plugged in** versus **time spent refueling at a gas station**, especially on longer trips.
  - Deliver clear, practical takeaways—such as charging at home overnight to reduce costs, or opting for a hybrid/gas vehicle when public chargers are scarce on daily routes.
- **Stakeholders:** Everyday drivers considering or operating an EV vs. gas car, and fleet managers evaluating vehicle operating costs and route logistics.
- **Success Criteria:** A clean, reproducible, visually intuitive comparison backed by reconciled real-world records that directly informs cost, time, and convenience trade-offs.

## Data Understanding

### Planned Data Sources

Data is drawn from real-world records across multiple platforms and receipts:

- **Electricity bills / home meters** (home charging usage and peak vs. off-peak tariff rates)
- **Public charging receipts / charging apps** (session cost, kWh delivered, charger speed/tier, duration)
- **Fuel station prices / gas receipts** (price per liter, liters purchased, total cost)
- **Driving distance logs / car dashboards** (kilometers driven across comparable periods or trips)
- **Charging and refueling time records** (active charge/refuel time and wait time where recorded)

### Data Quality & Investigation Checks

Because records originate from separate sources (home meters, charging apps, gas receipts, and car dashboards), incoming data is verified to confirm:

- Entries align consistently across dates, vehicles, and trips
- **Costs**, energy/fuel quantities (**kWh** or **liters**), and **kilometers driven** are clearly recorded
- Missing entries, mismatched units, and duplicate receipts are flagged before analysis

### Key Fields to Track

| Field | Unit / Type | Source | Description |
| :--- | :--- | :--- | :--- |
| `date` | Date | Bills / receipts / logs | Date of the charging session, refueling stop, or trip log |
| `vehicle_type` | Category (`EV` / `Gas`) | Driving log | Powertrain type being compared |
| `energy_source` | Category (`Home` / `Public` / `Gas Station`) | Bills / apps / receipts | Distinguishes home charging, public fast charging, and gas stations |
| `tariff_period` | Category (`Peak` / `Off-Peak` / `N/A`) | Electricity bill / app | Time-of-use rate tier for charging cost comparisons |
| `quantity` | Numeric (`kWh` or `L`) | Meters / receipts | Electricity delivered or fuel purchased |
| `total_cost` | Numeric (standardized currency) | Bills / receipts | Total amount paid for the session or fill-up |
| `distance_km` | Numeric (`km`) | Driving logs / dashboards | Kilometers driven corresponding to the record |
| `duration_min` | Numeric (`minutes`) | Time records / apps | Time spent plugged in or refueling at a gas station |

## Screenshots of Visualizations/Results

_Visualizations and final results have not been generated yet. Once the analysis phase is complete, exported charts will be stored in an `images/` folder and embedded here._

### Planned Visual Comparisons

1. **Cost per Kilometer (EV vs. Gasoline):** Side-by-side comparison using standardized currency and units, separating home charging from faster public charging rates.
2. **Peak vs. Off-Peak Charging Savings:** Breakdown showing monthly cost savings from overnight/off-peak home charging.
3. **Time Spent Plugged In vs. Refueling:** Comparison of charging time (including long-trip stops) versus time spent at a gas station.
4. **Practical Decision Takeaways:** Visual summary highlighting when overnight home charging is most cost-effective and when a hybrid/gas vehicle fits better (e.g., daily routes with scarce public chargers).

## Technologies

Tools planned for data preparation, analysis, visualization, and documentation:

- **Spreadsheets:** Cleaning receipts, standardizing units, and building summary comparisons (e.g., Excel / Google Sheets)
- **SQL:** Structuring, deduplicating, joining, and querying meter, receipt, and driving log tables
- **Data Visualization / Charting:** Building simple side-by-side visual comparisons for drivers and fleet managers
- **Documentation & Version Control:** Markdown, Git, and GitHub

## Setup

This repository currently holds the project documentation (`README.md`).

```bash
# Clone the repository
git clone https://github.com/PrimeXyy/hw_1.git

# Navigate into the project directory
cd hw_1
```

As datasets, SQL queries, spreadsheets, and chart exports are added, instructions for running queries or opening analysis workbooks will be documented here.

> **Note:** Before uploading personal electricity bills, charging receipts, or driving logs to this public repository, remove or anonymize any sensitive personal or billing details.

## Approach

This project follows the six-step **Data Analysis Lifecycle**:

1. **Asking the Question**
   Start with what matters most to drivers and fleet managers: *“Which is cheaper to run per month—an EV or a gas car?”* and *“Why do some drivers spend more time refueling or waiting to charge on long trips?”*
2. **Getting the Data**
   Collect real-world figures from electricity bills, public charging receipts, fuel station prices, driving distance logs, and charging/refueling time records.
3. **Investigating the Data**
   Cross-check records gathered from home meters, charging apps, gas receipts, and car dashboards to ensure they align and that costs, kWh or liters, and kilometers driven are clearly recorded without missing entries.
4. **Preparing the Data**
   Clean and standardize records prior to comparison: remove duplicate receipts, standardize units (**cost per kilometer** in a single currency), and separate **home charging** from faster **public charging** rates.
5. **Analyzing the Data**
   Use spreadsheets, SQL, or charts to compare EV and gasoline side by side—focusing on cost per kilometer, peak vs. off-peak charging savings, and time spent plugged in versus at a gas station.
6. **Presenting the Results**
   Deliver a simple, visual comparison for drivers and fleet managers alongside practical takeaways—such as charging at home overnight to lower costs, or choosing a hybrid/gas car if public chargers are scarce on daily routes.

### Current & Planned Structure

```text
hw_1/
├── README.md        # Project overview and Data Analysis Lifecycle plan
├── data/            # (Planned) Anonymized electricity, charging, fuel, and distance records
├── sql/             # (Planned) Data cleaning and comparison queries
├── spreadsheets/    # (Planned) Analysis workbooks
└── images/          # (Planned) Exported charts and visual comparisons
```

## Status

- **Current Status:** `In Progress — Project Plan & README Complete`

### Progress Checklist

- [x] **1. Asking the Question:** Defined core cost, time, and convenience questions
- [ ] **2. Getting the Data:** Collect electricity bills, charging receipts, fuel prices, distance logs, and time records
- [ ] **3. Investigating the Data:** Verify cross-source alignment, units, and missing entries
- [ ] **4. Preparing the Data:** Deduplicate receipts, standardize cost/km and currency, separate home vs. public charging
- [ ] **5. Analyzing the Data:** Compare cost/km, peak vs. off-peak savings, and charging vs. refueling time
- [ ] **6. Presenting the Results:** Create visual comparisons and practical takeaways for drivers and fleet managers

## Credits

- **Author:** Thoura — [@PrimeXyy](https://github.com/PrimeXyy)
- **Data Sources:** _To be cited here once real-world bills, receipts, fuel price sources, and driving logs are collected._
- **License:** _Not yet specified._
