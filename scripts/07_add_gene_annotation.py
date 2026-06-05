import pandas as pd

# =========================
# Load filtered counts
# =========================

counts = pd.read_csv(
    "data/processed/filtered_counts.csv"
)

print("Counts shape:")
print(counts.shape)

# =========================
# Load annotation table
# =========================

annot = pd.read_csv(
    "data/raw/Human.GRCh38.p13.annot.tsv.gz",
    sep="\t",
    compression="gzip"
)

annot = annot[
    ["GeneID", "Symbol", "Description"]
].copy()

print("\nAnnotation shape:")
print(annot.shape)

# =========================
# Ensure matching datatype
# =========================

counts["GeneID"] = counts["GeneID"].astype(str)
annot["GeneID"] = annot["GeneID"].astype(str)

# =========================
# Merge
# =========================

merged = counts.merge(
    annot,
    on="GeneID",
    how="left"
)

# Put annotation columns first

sample_cols = [
    c for c in merged.columns
    if c not in ["GeneID", "Symbol", "Description"]
]

merged = merged[
    ["GeneID", "Symbol", "Description"]
    + sample_cols
]

# =========================
# Save
# =========================

merged.to_csv(
    "data/processed/annotated_counts.csv",
    index=False
)

print("\nMerged shape:")
print(merged.shape)

print("\nMissing symbols:")
print(merged["Symbol"].isna().sum())

print("\nSaved:")
print("data/processed/annotated_counts.csv")