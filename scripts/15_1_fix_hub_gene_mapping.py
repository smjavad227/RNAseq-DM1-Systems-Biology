import pandas as pd

# load hub genes
hub = pd.read_csv("results/networks/final_consensus_hub_genes.csv")

# load STRING alias mapping (FIXED APPROACH)
alias = pd.read_csv(
    "results/networks/string_network_raw.tsv",
    sep="\t"
)

# keep only useful columns (STRING format safe handling)
alias = alias[["preferredName_A", "preferredName_B"]].dropna()

# build unified gene list
alias.columns = ["gene", "Symbol"]

# clean hub IDs (keep raw for record)
hub_safe = hub.copy()

# FIX: extract only ENSP core
hub_safe["clean_id"] = hub_safe["gene"].str.replace("9606.", "", regex=False)

# IMPORTANT: STRING mapping via interaction nodes
mapping = pd.concat([
    alias.rename(columns={"gene": "clean_id", "Symbol": "Symbol_A"})
])

# merge fallback strategy
hub_annot = hub_safe.merge(
    mapping,
    on="clean_id",
    how="left"
)

# save safe output
hub_annot.to_csv("results/networks/hub_genes_annotated_FIXED.csv", index=False)

print(hub_annot.head())