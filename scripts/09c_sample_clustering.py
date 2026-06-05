import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, dendrogram
from scipy.spatial.distance import squareform

# ---------------------------
# Load correlation matrix
# ---------------------------
print("Loading correlation matrix...")

corr_df = pd.read_csv(
    "results/qc/sample_correlation.csv",
    index_col=0
)

corr = corr_df.values

print("Correlation shape:", corr.shape)

# ---------------------------
# Convert similarity → distance
# ---------------------------
# distance = 1 - correlation
dist = 1 - corr

# Fix numerical issues
np.fill_diagonal(dist, 0)

# ---------------------------
# Convert to condensed form (required for linkage)
# ---------------------------
condensed_dist = squareform(dist)

# ---------------------------
# Hierarchical clustering
# ---------------------------
print("Running hierarchical clustering...")

Z = linkage(condensed_dist, method="average")

# ---------------------------
# Plot dendrogram
# ---------------------------
plt.figure(figsize=(12, 6))

dendrogram(
    Z,
    labels=corr_df.index,
    leaf_rotation=90,
    leaf_font_size=8
)

plt.title("Hierarchical Clustering of DM1 Samples")
plt.ylabel("Distance (1 - correlation)")
plt.tight_layout()

# ---------------------------
# Save output
# ---------------------------
out_path = "figures/qc/sample_dendrogram.png"
plt.savefig(out_path, dpi=300)

print(f"Saved dendrogram → {out_path}")