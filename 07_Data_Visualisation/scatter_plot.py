import matplotlib.pyplot as plt

# Drug concentration and corresponding cell viability
concentration = [0, 1, 5, 10, 25, 50, 100]
viability = [100, 95, 85, 72, 50, 30, 15]

# Create scatter plot
plt.scatter(concentration, viability)

# Add labels and title
plt.xlabel("Drug Concentration (µM)")
plt.ylabel("Cell Viability (%)")
plt.title("Drug Concentration vs Cell Viability")

# Save graph
plt.savefig("drug_response_scatter.png", dpi=300, bbox_inches="tight")
plt.close()

print("Scatter plot saved successfully!")
