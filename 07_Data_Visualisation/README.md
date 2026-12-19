# Session 7: Data Visualisation

## Overview
This session introduces data visualisation in Python using Matplotlib. Biological datasets were used to create different types of plots commonly used to present experimental results.

## Topics Covered
- Introduction to Matplotlib
- Creating bar plots
- Displaying standard deviation using error bars
- Creating scatter plots
- Creating line plots
- Adding titles, axis labels, markers and grid lines
- Saving plots as high-resolution PNG images

## Practical Exercises

### 1. Bar Plot
**File:** `bar_plot.py`

Created a bar plot comparing cell viability across three treatment groups:
- Control
- Drug A
- Drug B

Standard deviation was displayed using error bars.

**Output:** `cell_viability_barplot.png`

### 2. Scatter Plot
**File:** `scatter_plot.py`

Created a scatter plot to examine the relationship between drug concentration and cell viability.

**Output:** `drug_response_scatter.png`

### 3. Line Plot
**File:** `line_plot.py`

Created a line plot showing changes in cell viability over time following drug treatment.

**Output:** `cell_viability_timecourse.png`

## Key Functions Used

| Function | Purpose |
|---|---|
| `plt.bar()` | Creates bar plots |
| `plt.scatter()` | Creates scatter plots |
| `plt.plot()` | Creates line plots |
| `plt.xlabel()` | Labels the x-axis |
| `plt.ylabel()` | Labels the y-axis |
| `plt.title()` | Adds a plot title |
| `plt.grid()` | Adds grid lines |
| `plt.savefig()` | Saves a plot as an image |
| `plt.close()` | Closes the figure |

## Key Learning
Matplotlib can be used to visualise biological and experimental datasets. Bar plots are useful for comparing groups, scatter plots for examining relationships between variables, and line plots for displaying trends over time.
