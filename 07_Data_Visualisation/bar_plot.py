import matplotlib.pyplot as plt

# Experimental data
treatments = ["Control", "Drug A", "Drug B"]
viability = [98.4, 73.8, 46.2]
sd = [2.70, 3.03, 3.03]

# Create bar plot
plt.bar(treatments, viability, yerr=sd, capsize=5)

# Labels and title
plt.xlabel("Treatment Groups")
plt.ylabel("Cell Viability (%)")
plt.title("Effect of Drug Treatment on Cell Viability")

plt.ylim(0, 120)

# Save graph
plt.savefig("cell_viability_barplot.png", dpi=300, bbox_inches="tight")

print("Graph saved successfully!")

plt.close()
