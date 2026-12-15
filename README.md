# Capstone Project — CO2 Emissions by Country (OWID)

**Group:** 2
**Course:** DSS201

##  Members

| Full Name      | Student Code  | Major          |
|----------------|---------------|----------------|
| Abdullah Gohar | 81250099      | STAT           |
| Zeyad Hafez    | 81250072      | STAT           |

## Dataset

Our World in Data — CO2 and Greenhouse Gas Emissions
Source: https://github.com/owid/co2-data/blob/master/owid-co2-data.csv

## Project Structure

```
.
├── README.md
├── utils.py                      # File-reading helper functions
├── analysis.ipynb      # Main analysis notebook
├── data/
│   ├── raw/                      # Original CSV + lookup .txt files
│   └── clean/                    # Cleaned dataset + summary tables
└── figures/                      # Saved chart images (.png, 150 dpi)
```

## How to Run

1. Place the raw data files in `data/raw/` (`owid-co2-data.csv`, `data_dictionary.txt`, `country_groups.txt`).
2. Open `analysis.ipynb`.
3. Restart the kernel and run all cells top to bottom.
4. Cleaned data, summary tables, and all 6 charts are written to `data/clean/` and `figures/` automatically.

## What's in the Analysis

1. Load the raw CSV and a data dictionary using custom functions in `utils.py`.
2. Inspect and clean the data (drop non-country rows, filter to 1950+, handle missing values, fix data types, remove duplicates).
3. Engineer new columns (decade, emitter_level, coal_share_pct, gdp_per_capita) and flag outliers with the IQR rule.
4. Merge in a country→group lookup (G7, BRICS, GCP, Other).
5. Build two groupby summary tables and one pivot table.
6. Produce 6 charts: a distribution histogram, a group comparison bar chart, a trend-over-time line chart, a scatter plot with trend line, and a multi-panel summary figure.
7. Answer three research questions (group comparison, change over time, GDP–CO2 relationship) with supporting numbers and stated limitations.

## Use of AI Assistance

We used Claude (Anthropic) during this project in two ways: to help write and debug parts of the analysis code, and to get line-by-line explanations of code so we could understand and explain it ourselves. All code in the notebook and `utils.py` was reviewed and understood by both group members before submission.
