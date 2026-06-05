import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Loading normalized counts...")

df = pd.read_csv(
    "data/processed/normalized_counts.csv",
    index_col=0
)

print("Shape:", df.shape)

# log transform for visualization
log_df = np.log2(df + 1)

plt.figure(figsize=(14, 6))

plt.boxplot(
    log_df.values,
    showfliers=False
)

plt.title("Normalized Expression Distribution Across Samples")
plt.ylabel("log2(normalized counts + 1)")
plt.xlabel("Samples")

plt.tight_layout()

out_path = "figures/qc/normalized_boxplot.png"

plt.savefig(out_path, dpi=300)

print(f"Saved → {out_path}")