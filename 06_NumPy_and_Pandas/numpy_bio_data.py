import numpy as np

# Cell viability measurements (%)
control = np.array([98, 102, 95, 100, 97])
drug_a = np.array([75, 72, 78, 70, 74])
drug_b = np.array([45, 50, 48, 42, 46])

# Calculate mean viability
print("Control mean:", np.mean(control))
print("Drug A mean:", np.mean(drug_a))
print("Drug B mean:", np.mean(drug_b))

# Calculate standard deviation
print("Control SD:", np.std(control, ddof=1))
print("Drug A SD:", np.std(drug_a, ddof=1))
print("Drug B SD:", np.std(drug_b, ddof=1))

