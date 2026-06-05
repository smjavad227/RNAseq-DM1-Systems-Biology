import pandas as pd

# load hub genes (already processed)
hub = pd.read_csv("results/networks/hub_genes_final.csv")

# try direct symbol extraction if exists
print(hub.head())
print(hub.columns)

# save clean version for GitHub
hub.to_csv("results/networks/hub_genes_CLEAN.csv", index=False)