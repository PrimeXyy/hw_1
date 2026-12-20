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

> **Note:** The charts below use **illustrative sample data** (clearly badged on every image) to preview the comparison layout before real electricity bills, charging receipts, fuel station prices, and driving logs are collected. Replace the assumptions in [`scripts/generate_charts.py`](scripts/generate_charts.py) once actual records are ready.

### 1. Energy Cost per Kilometer (EV vs. Hybrid & Gasoline)

![Energy Cost per Kilometer: EV Charging vs. Hybrid and Gasoline](images/01-cost-per-km.png)

- **Key Takeaway:** Under the illustrative rates, EV overnight home off-peak charging (`$0.020/km`, `$24/mo`) is **77% cheaper** than gasoline (`$0.090/km`, `$108/mo`), whereas relying solely on public DC fast charging (`$0.077/km`, `$92/mo`) costs **3.8× more** than home off-peak and exceeds a hybrid (`$0.058/km`, `$69/mo`).

### 2. Peak vs. Off-Peak Charging: 12-Month Cost & Annual Savings

![Peak vs. Off-Peak Charging: 12-Month Cost and Annual Savings](images/02-monthly-cost-peak-offpeak.png)

- **Key Takeaway:** Shifting home charging from peak (`$0.28/kWh`) to overnight off-peak (`$0.12/kWh`) adds **`$392/yr` (`$33/mo`)** in extra annual savings on top of switching from gasoline, for up to **`$1,002/yr`** saved over 14,400 km.

### 3. Time Spent Plugged In vs. at a Gas Station

![Time Spent Plugged In vs. at a Gas Station](images/03-time-refueling-vs-charging.png)

- **Key Takeaway:** Home AC charging takes hours while parked overnight, but requires only ~`1 min` of hands-on plug/unplug effort (`~4 min/mo`). In contrast, public-only DC charging adds substantial active waiting and queue overhead—`~28–40 min` per ~300 km stop (`~112 min/mo`) compared with `~6 min` per gas station fill-up (`~12 min/mo`).

### 4. Practical Decision Guide: EV vs. Hybrid vs. Gasoline

![Practical Decision Guide: EV vs. Hybrid vs. Gasoline](images/04-convenience-decision-matrix.png)

- **Key Takeaway:** Overnight home charging plus abundant public fast chargers makes an EV the strongest overall fit; when home charging is unavailable or public chargers are scarce on daily/long routes, a hybrid or gasoline car often delivers better time convenience or competitive cost per kilometer.

### Illustrative Assumptions

| Parameter | Illustrative Value |
| :--- | :--- |
| Monthly distance | `1,200 km/mo` (`14,400 km/yr`) |
| EV efficiency (wall-to-wheel) | `0.17 kWh/km` (~5.9 km/kWh, incl. charging loss) |
| Hybrid efficiency | `4.8 L/100 km` (~20.8 km/L) |
| Gasoline car efficiency | `7.5 L/100 km` (~13.3 km/L) |
| Home Off-Peak / Peak electricity | `$0.12` / `$0.28` per kWh |
| Public DC Fast charging | `$0.45` per kWh |
| Gasoline price | `$1.20` per L |
| DC Fast / Home AC charging rate | `~140 kW` avg (10–80%) / `7.4 kW` overnight |

## Technologies

Tools used and planned for data preparation, analysis, visualization, and documentation:

- **Python (`matplotlib`, `numpy`):** Generating reproducible comparison charts (`scripts/generate_charts.py`)
- **Spreadsheets:** Cleaning receipts, standardizing units, and building summary comparisons (e.g., Excel / Google Sheets)
- **SQL:** Structuring, deduplicating, joining, and querying meter, receipt, and driving log tables
- **Documentation & Version Control:** Markdown, Git, and GitHub

## Setup

Clone the repository and (optionally) regenerate the illustrative charts locally:

```bash
# 1. Clone the repository
git clone https://github.com/PrimeXyy/hw_1.git

# 2. Navigate into the project directory
cd hw_1

# 3. (Optional) Create a virtual environment and install dependencies
python3 -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 4. Regenerate the 4 PNG charts into images/
python3 scripts/generate_charts.py
```

To plug in real collected data, update the assumption constants at the top of [`scripts/generate_charts.py`](scripts/generate_charts.py) (or replace the script with reads from your cleaned CSV/SQL exports) and re-run step 4.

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
├── README.md                  # Project overview, findings preview, and lifecycle plan
├── requirements.txt           # Python dependencies for chart generation
├── images/                    # Exported visualization PNGs
│   ├── 01-cost-per-km.png
│   ├── 02-monthly-cost-peak-offpeak.png
│   ├── 03-time-refueling-vs-charging.png
│   └── 04-convenience-decision-matrix.png
├── scripts/
│   └── generate_charts.py     # Reproducible chart generator (illustrative assumptions)
├── data/                      # (Planned) Anonymized electricity, charging, fuel, and distance records
├── sql/                       # (Planned) Data cleaning and comparison queries
└── spreadsheets/              # (Planned) Analysis workbooks
```

## Status

- **Current Status:** `In Progress — Project Plan & Illustrative Visualizations Complete`

### Progress Checklist

- [x] **1. Asking the Question:** Defined core cost, time, and convenience questions
- [ ] **2. Getting the Data:** Collect real electricity bills, charging receipts, fuel prices, distance logs, and time records
- [ ] **3. Investigating the Data:** Verify cross-source alignment, units, and missing entries
- [ ] **4. Preparing the Data:** Deduplicate receipts, standardize cost/km and currency, separate home vs. public charging
- [ ] **5. Analyzing the Data:** Illustrative cost/time comparison charts created (`scripts/generate_charts.py`); awaiting real data
- [ ] **6. Presenting the Results:** Draft visual summary and decision matrix added; to be updated with real-world findings

## Credits

- **Author:** Thoura — [@PrimeXyy](https://github.com/PrimeXyy)
- **Data Sources:** _To be cited here once real-world bills, receipts, fuel price sources, and driving logs are collected._
- **License:** _Not yet specified._
