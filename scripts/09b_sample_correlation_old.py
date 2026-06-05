import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# Load normalized counts
# =========================

expr = pd.read_csv(
    "data/processed/normalized_counts.csv",
    index_col=0
)

metadata = pd.read_csv(
    "metadata/dm1_tibialis_metadata.csv"
)

metadata = metadata.set_index("sample")

print("Expression matrix:", expr.shape)

# =========================
# Log transform
# =========================

expr_log = np.log2(expr + 1)

# samples × genes
X = expr_log.T

print("Analysis matrix:", X.shape)

# =========================
# Correlation (SAFE: 57 × 57)
# =========================

print("Computing sample correlation...")

corr = X.corr()

corr.to_csv(
    "results/qc/sample_correlation_matrix.csv"
)

# =========================
# Heatmap
# =========================

plt.figure(figsize=(10, 8))

sns.heatmap(
    corr,
    cmap="viridis"
)

plt.title("Sample Correlation Heatmap (DM1 vs Control)")

plt.tight_layout()

plt.savefig(
    "figures/qc/correlation_heatmap.png",
    dpi=300
)

plt.close()

print("\nDone.")

print("Saved:")
print("figures/qc/correlation_heatmap.png")
print("results/qc/sample_correlation_matrix.csv")