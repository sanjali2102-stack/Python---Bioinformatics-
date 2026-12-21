import pandas as pd
from scipy.stats import f_oneway

# Experimental cell viability data (%)
control = [97, 99, 101, 96, 99]
drug_a = [72, 75, 70, 76, 75]
drug_b = [45, 48, 43, 47, 48]

# Perform one-way ANOVA
f_statistic, p_value = f_oneway(control, drug_a, drug_b)

print("One-way ANOVA Results")
print("---------------------")
print("F-statistic:", f_statistic)
print("P-value:", p_value)

if p_value < 0.05:
    print("The difference between groups is statistically significant.")
else:
    print("No statistically significant difference was detected.")
