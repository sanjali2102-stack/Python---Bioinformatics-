from statsmodels.stats.multicomp import pairwise_tukeyhsd

# Experimental data
viability = [
    97, 99, 101, 96, 99,
    72, 75, 70, 76, 75,
    45, 48, 43, 47, 48
]

groups = (
    ["Control"] * 5 +
    ["Drug A"] * 5 +
    ["Drug B"] * 5
)

# Perform Tukey's HSD test
result = pairwise_tukeyhsd(
    endog=viability,
    groups=groups,
    alpha=0.05
)

print(result)
