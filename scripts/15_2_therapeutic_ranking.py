import pandas as pd

# Load cleaned hub genes
df = pd.read_csv("results/networks/hub_genes_CLEAN.csv")

# Basic sanity check
print(df.columns)
print(df.head())

# Score definition (simple + interpretable for CV/paper)
df["therapeutic_score"] = (
    df["degree_norm"] * 0.4 +
    df["hub_score"] * 0.4 +
    df["betweenness"] * 0.2
)

# Sort by importance
df = df.sort_values("therapeutic_score", ascending=False)

# Save results
df.to_csv("results/networks/therapeutic_ranked_genes.csv", index=False)

print(df.head(10))