import pandas as pd

data = {
    "Treatment": [
        "Control", "Control", "Control", "Control", "Control",
        "Drug A", "Drug A", "Drug A", "Drug A", "Drug A",
        "Drug B", "Drug B", "Drug B", "Drug B", "Drug B"
    ],
    "Viability": [
        98, 102, 95, 100, 97,
        75, 72, 78, 70, 74,
        45, 50, 48, 42, 46
    ]
}

df = pd.DataFrame(data)

# Group observations by treatment
summary = df.groupby("Treatment")["Viability"].agg(
    ["mean", "std", "min", "max"]
)

print("Treatment-wise Summary:")
print(summary)
