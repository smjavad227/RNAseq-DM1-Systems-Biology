import pandas as pd

# metadata
meta = pd.read_csv(
    "metadata/dm1_tibialis_metadata.csv"
)

samples = meta["sample"].tolist()

# raw counts
counts = pd.read_csv(
    "data/raw/GSE86356_raw_counts_GRCh38.p13_NCBI.tsv.gz",
    sep="\t"
)

selected_cols = ["GeneID"] + samples

counts = counts[selected_cols]

print("Count matrix shape:")
print(counts.shape)

counts.to_csv(
    "data/processed/dm1_tibialis_counts.csv",
    index=False
)

print("\nSaved:")
print("data/processed/dm1_tibialis_counts.csv")