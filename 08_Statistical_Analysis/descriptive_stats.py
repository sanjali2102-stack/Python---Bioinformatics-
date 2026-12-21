import numpy as np
import pandas as pd

# Experimental cell viability data (%)
data = {
    "Control": [97, 99, 101, 96, 99],
    "Drug A": [72, 75, 70, 76, 75],
    "Drug B": [45, 48, 43, 47, 48]
}

# Convert data into a DataFrame
df = pd.DataFrame(data)

# Calculate descriptive statistics
print("Descriptive Statistics")
print("----------------------")

print("Mean:")
print(df.mean())

print("\nMedian:")
print(df.median())

print("\nStandard Deviation:")
print(df.std())

print("\nVariance:")
print(df.var())
