import pandas as pd

# Read experimental data
df = pd.read_csv("cell_viability.csv")

# Display the dataset
print("Experimental Data:")
print(df)

# Display summary statistics
print("\nSummary Statistics:")
print(df.describe())
