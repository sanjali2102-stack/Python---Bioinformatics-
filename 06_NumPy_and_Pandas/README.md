# Session 6: NumPy and Pandas for Biological Data

## Overview

This session introduces NumPy and Pandas for numerical computation and structured biological data analysis, using an illustrative cell viability dataset.

## 1. NumPy for Biological Data

Used NumPy arrays to store cell viability measurements from control and drug-treated groups.

Functions explored:
- `np.array()` – creates numerical arrays.
- `np.mean()` – calculates mean values.
- `np.std(ddof=1)` – calculates sample standard deviation.

Practical file: `numpy_bio_data.py`

## 2. Creating Pandas DataFrames

Introduced DataFrames for organising experimental observations into rows and columns.

Concepts:
- `pd.DataFrame()` – creates a DataFrame.
- `df.shape` – returns dataset dimensions.
- `df.columns` – retrieves column names.

## 3. Filtering and Selecting Data

Explored:
- Selecting individual columns.
- Filtering observations using Boolean conditions.
- Calculating statistics for selected treatment groups.

## 4. Grouping and Summary Statistics

Used `groupby()` and `agg()` to calculate treatment-wise:
- Mean
- Standard deviation
- Minimum
- Maximum

## 5. Reading CSV Files

Used `pd.read_csv()` to import experimental measurements from a CSV file.

Used `df.describe()` to generate descriptive statistics, including count, mean, standard deviation, quartiles and range.

## Files in This Session

| File | Description |
|---|---|
| `numpy_bio_data.py` | NumPy analysis of cell viability |
| `pandas_basics.py` | DataFrame creation, filtering and grouping |
| `cell_viability.csv` | Sample experimental dataset |
| `read_csv.py` | CSV import and descriptive statistics |

## Key Takeaways

- NumPy supports efficient numerical calculations.
- Pandas organises biological data into structured DataFrames.
- Filtering and grouping simplify experimental data analysis.
- CSV files can be imported directly into Pandas.
- Descriptive statistics help summarise experimental measurements.
