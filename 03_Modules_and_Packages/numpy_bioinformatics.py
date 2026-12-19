import numpy as np

# GC content measurements from five DNA sequences
gc_values = np.array([45.2, 51.8, 62.4, 38.7, 49.5])

# Calculate statistics
mean_gc = np.mean(gc_values)
min_gc = np.min(gc_values)
max_gc = np.max(gc_values)

# Display results
print("GC Content Values:", gc_values)
print(f"Mean GC Content: {mean_gc:.2f}%")
print(f"Minimum GC Content: {min_gc:.2f}%")
print(f"Maximum GC Content: {max_gc:.2f}%")
