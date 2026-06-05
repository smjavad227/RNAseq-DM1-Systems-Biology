import pandas as pd

meta = pd.read_csv("metadata/sample_metadata.csv")

# Tibialis samples only
tib = meta[meta["tissue"] == "Tibialis anterior muscle"].copy()

# Define condition
tib["condition"] = "Other"

tib.loc[
    tib["disease"] == "myotonic dystrophy type 1",
    "condition"
] = "DM1"

tib.loc[
    tib["disease"].isna(),
    "condition"
] = "Control"

# Remove Duchenne and anything else
tib = tib[tib["condition"].isin(["DM1", "Control"])]

print(tib["condition"].value_counts())

print()
print("Final metadata shape:")
print(tib.shape)

tib.to_csv(
    "metadata/dm1_tibialis_metadata.csv",
    index=False
)