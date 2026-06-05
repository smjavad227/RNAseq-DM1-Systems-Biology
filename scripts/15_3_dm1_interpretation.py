import pandas as pd

df = pd.read_csv("results/networks/therapeutic_ranked_genes.csv")

top10 = df.head(10)

print("TOP DM1 THERAPEUTIC CANDIDATES")
print(top10[["gene_symbol", "therapeutic_score"]])

top10.to_csv("results/networks/top10_therapeutic_candidates.csv", index=False)