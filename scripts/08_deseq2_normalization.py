import pandas as pd
from pydeseq2.dds import DeseqDataSet

# =========================
# Load counts
# =========================

counts = pd.read_csv(
    "data/processed/filtered_counts.csv"
)

# GeneID becomes index

counts = counts.set_index("GeneID")

# Transpose:
# rows = samples
# columns = genes

counts = counts.T

counts = counts.astype(int)

print("Counts shape:")
print(counts.shape)

# =========================
# Load metadata
# =========================

metadata = pd.read_csv(
    "metadata/dm1_tibialis_metadata.csv"
)

metadata = metadata.set_index("sample")

metadata = metadata.loc[counts.index]

print("\nMetadata shape:")
print(metadata.shape)

print("\nCondition counts:")
print(metadata["condition"].value_counts())

# =========================
# Build DESeq2 object
# =========================

dds = DeseqDataSet(
    counts=counts,
    metadata=metadata,
    design="~condition",
    quiet=False
)

print("\nEstimating size factors...")

dds.fit_size_factors()

# =========================
# Extract normalized counts
# =========================

normalized = pd.DataFrame(
    dds.layers["normed_counts"],
    index=dds.obs_names,
    columns=dds.var_names
)

# Back to genes × samples

normalized = normalized.T

normalized.to_csv(
    "data/processed/normalized_counts.csv"
)

print("\nNormalized matrix shape:")
print(normalized.shape)

print("\nSaved:")
print("data/processed/normalized_counts.csv")