import pandas as pd
import numpy as np

from sklearn.decomposition import PCA

import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# Load data
# =========================

expr = pd.read_csv(
    "data/processed/normalized_counts.csv",
    index_col=0
)

metadata = pd.read_csv(
    "metadata/dm1_tibialis_metadata.csv"
)

metadata = metadata.set_index("sample")

print("Expression matrix:")
print(expr.shape)

print("\nMetadata:")
print(metadata.shape)

# =========================
# Log transform
# =========================

expr_log = np.log2(expr + 1)

# rows=samples, cols=genes

X = expr_log.T

print("\nAnalysis matrix:")
print(X.shape)

# =========================
# PCA
# =========================

pca = PCA(n_components=2)

pcs = pca.fit_transform(X)

pca_df = pd.DataFrame(
    {
        "PC1": pcs[:, 0],
        "PC2": pcs[:, 1],
        "condition": metadata.loc[X.index, "condition"].values
    },
    index=X.index
)

# =========================
# Save coordinates
# =========================

pca_df.to_csv(
    "results/qc/pca_coordinates.csv"
)

# =========================
# Save variance explained
# =========================

variance_df = pd.DataFrame(
    {
        "PC": ["PC1", "PC2"],
        "ExplainedVariance": pca.explained_variance_ratio_
    }
)

variance_df.to_csv(
    "results/qc/pca_variance_explained.csv",
    index=False
)

# =========================
# Plot
# =========================

plt.figure(figsize=(8,6))

sns.scatterplot(
    data=pca_df,
    x="PC1",
    y="PC2",
    hue="condition"
)

plt.title("PCA: DM1 vs Control")

plt.tight_layout()

plt.savefig(
    "figures/qc/pca_plot.png",
    dpi=300
)

plt.close()

print("\nDone.")
print("\nSaved:")
print("figures/qc/pca_plot.png")
print("results/qc/pca_coordinates.csv")
print("results/qc/pca_variance_explained.csv")

print("\nVariance explained:")
print(variance_df)