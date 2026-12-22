# Summer Olympics Data Analysis (1896–2016)
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://olympicanalysis-1-yqsdxqtdmedyrr6lummcxg.streamlit.app/)

**Live App:** https://olympicanalysis-1-yqsdxqtdmedyrr6lummcxg.streamlit.app/

An exploratory data analysis (EDA) project analyzing historical Summer Olympic Games data using Python, Pandas, NumPy, Matplotlib, and Seaborn.

## Project Overview

This notebook processes over a century of Olympic athlete and event records to compute accurate country-level medal tallies, track the growth of the Games over time, and visualize how sports and events have evolved across editions.

## Datasets

The notebook uses two CSV files :

- **`athlete_events.csv`**: Contains 271,116 rows and 15 columns detailing individual athlete appearances (`ID`, `Name`, `Sex`, `Age`, `Height`, `Weight`, `Team`, `NOC`, `Games`, `Year`, `Season`, `City`, `Sport`, `Event`, `Medal`).
- **`noc_regions.csv`**: Maps National Olympic Committee (`NOC`) three-letter codes to country/region names (`region`, `notes`).

## Key Steps & Features

### 1. Data Cleaning & Preprocessing
- **Season Filtering**: Filtered the dataset to focus exclusively on the **Summer Olympics** (`222,552` rows).
- **Region Mapping**: Left-joined `athlete_events.csv` with `noc_regions.csv` on `NOC`.
- **Deduplication**: Identified and removed `1,385` exact duplicate rows (resulting in `221,167` records).
- **One-Hot Encoding**: Encoded the `Medal` column into binary `Bronze`, `Gold`, and `Silver` columns using `pd.get_dummies()`.
- **Team-Event Deduplication**: Removed duplicate medal entries for team sports using `["Team", "NOC", "Games", "Year", "City", "Sport", "Event", "Medal"]` so that each team medal is counted once rather than once per player.

### 2. Dynamic Medal Tally (`fetch_medal_tally`)
A reusable function `fetch_medal_tally(year, country)` that returns `Gold`, `Silver`, `Bronze`, and `total` medal counts across four modes:
- **Overall / Overall**: All-time medal tally by region.
- **Specific Year / Overall**: Medal tally for a given Olympic year.
- **Overall / Specific Country**: Year-by-year medal history for a selected country.
- **Specific Year / Specific Country**: Medal breakdown for a country in a specific year.

### 3. Overall Statistics & Trends
- Computed summary metrics including **29 editions** (1896–2016) and **206 unique participating regions**, along with unique host cities, events, and athletes.
- Built time-series tables tracking:
  - Participating nations over time (`nation_over_time`)
  - Number of events over time (`events_over_years`)
  - Number of athletes over time (`participants_over_years`)

### 4. Visualization
- Generated a `Sport × Year` pivot table (52 sports × 29 editions) with missing values filled with `0`.
- Plotted a **Seaborn heatmap** showing the number of events held in each sport across every Summer Olympic Games from 1896 to 2016.

## Tech Stack

- **Language**: Python 3
- **Data Manipulation**: Pandas, NumPy
- **Visualization**: Seaborn, Matplotlib
- **Environment**: Jupyter Notebook

## Getting Started

1. **Install dependencies**:
   ```bash
   pip install numpy pandas matplotlib seaborn jupyter
