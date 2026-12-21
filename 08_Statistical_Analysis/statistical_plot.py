import pandas as pd
import matplotlib.pyplot as plt

# Experimental data
data = {
    "Control": [97, 99, 101, 96, 99],
    "Drug A": [72, 75, 70, 76, 75],
    "Drug B": [45, 48, 43, 47, 48]
}

df = pd.DataFrame(data)

# Calculate mean and standard deviation
means = df.mean()
sd = df.std()

# Create bar plot
plt.bar(means.index, means.values, yerr=sd.values, capsize=5)

plt.xlabel("Treatment Groups")
plt.ylabel("Cell Viability (%)")
plt.title("Cell Viability: Statistical Comparison")
plt.ylim(0, 120)

plt.savefig("statistical_comparison.png", dpi=300, bbox_inches="tight")
plt.close()

print("Statistical plot saved successfully!")
