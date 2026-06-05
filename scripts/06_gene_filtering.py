import pandas as pd

counts = pd.read_csv(
    "data/processed/dm1_tibialis_counts.csv"
)

expr = counts.drop(columns=["GeneID"])

keep = (expr >= 10).sum(axis=1) >= 12

filtered = counts.loc[keep].copy()

print("Original genes:")
print(counts.shape[0])

print("\nRetained genes:")
print(filtered.shape[0])

print("\nRemoved genes:")
print(counts.shape[0] - filtered.shape[0])

filtered.to_csv(
    "data/processed/filtered_counts.csv",
    index=False
)

print("\nSaved:")
print("data/processed/filtered_counts.csv")