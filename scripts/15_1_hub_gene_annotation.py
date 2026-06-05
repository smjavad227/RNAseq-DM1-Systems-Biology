import pandas as pd

# Load hub genes
hub = pd.read_csv("results/networks/final_consensus_hub_genes.csv")

# Load annotation
annot = pd.read_csv("data/raw/Human.GRCh38.p13.annot.tsv.gz", sep="\t")

# Create mapping table
mapping = annot[["EnsemblGeneID", "Symbol"]].dropna()

# Safe copy
hub_safe = hub.copy()

# Clean ENSP IDs
hub_safe["clean_id"] = hub_safe["gene"].str.replace("9606.", "", regex=False)

# Merge annotation
hub_annot = hub_safe.merge(
    mapping,
    left_on="clean_id",
    right_on="EnsemblGeneID",
    how="left"
)

# Save output
hub_annot.to_csv("results/networks/hub_genes_annotated.csv", index=False)

# Preview
print(hub_annot.head())