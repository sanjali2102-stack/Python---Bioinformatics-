import matplotlib.pyplot as plt

# Time after treatment and corresponding cell viability
time = [0, 6, 12, 24, 48, 72]
viability = [100, 96, 88, 70, 48, 30]

# Create line plot
plt.plot(time, viability, marker="o", linestyle="-")

# Add labels and title
plt.xlabel("Time after Treatment (hours)")
plt.ylabel("Cell Viability (%)")
plt.title("Time-dependent Effect of Drug Treatment")

# Add grid
plt.grid(True)

# Save graph
plt.savefig("cell_viability_timecourse.png", dpi=300, bbox_inches="tight")
plt.close()

print("Line plot saved successfully!")
