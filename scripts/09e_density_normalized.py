import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Loading normalized counts...")

df = pd.read_csv(
    "data/processed/normalized_counts.csv",
    index_col=0
)

print("Shape:", df.shape)

log_df = np.log2(df + 1)

plt.figure(figsize=(10, 6))

for sample in log_df.columns:
    log_df[sample].plot(
        kind="density",
        linewidth=1,
        alpha=0.5
    )

plt.title("Density Distribution of Normalized Expression")
plt.xlabel("log2(normalized counts + 1)")
plt.ylabel("Density")

plt.tight_layout()

out_path = "figures/qc/normalized_density.png"

plt.savefig(out_path, dpi=300)

print(f"Saved → {out_path}")