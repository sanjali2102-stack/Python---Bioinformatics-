# Session 8: Statistical Analysis with Python

## Overview
This session focuses on statistical analysis of biological and experimental datasets using Python, NumPy, Pandas, SciPy and Statsmodels.

## Topics Covered

- Descriptive statistics
- Mean, median, standard deviation and variance
- Hypothesis testing
- One-way ANOVA
- Interpretation of F-statistics and p-values
- Tukey's HSD post-hoc test
- Statistical data visualisation

## Practical Exercises

### 1. Descriptive Statistics
**File:** `descriptive_stats.py`

Calculated mean, median, standard deviation and variance for cell viability measurements across Control, Drug A and Drug B groups.

### 2. One-way ANOVA
**File:** `one_way_anova.py`

Performed one-way ANOVA to compare cell viability across three independent treatment groups.

The analysis identified a statistically significant difference between the groups (p < 0.05).

### 3. Tukey's HSD Test
**File:** `tukey_test.py`

Performed Tukey's Honestly Significant Difference test to identify significant pairwise differences following ANOVA.

All three pairwise comparisons were statistically significant.

### 4. Statistical Visualisation
**File:** `statistical_plot.py`

Created a bar plot displaying mean cell viability with standard deviation error bars.

**Output:** `statistical_comparison.png`

## Libraries Used

- NumPy
- Pandas
- Matplotlib
- SciPy
- Statsmodels

## Key Learning

Statistical methods help analyse biological datasets, compare experimental groups and evaluate whether observed differences are statistically significant.

One-way ANOVA identifies overall differences between groups, while Tukey's HSD identifies specific pairwise differences.
