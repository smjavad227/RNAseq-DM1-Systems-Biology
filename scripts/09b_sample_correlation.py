import numpy as np
import pandas as pd

# ---------------------------
# Load data
# ---------------------------
print("Loading data...")

df = pd.read_csv(
    "data/processed/normalized_counts.csv",
    index_col=0
)

print(f"Expression matrix: {df.shape}")

# ---------------------------
# Convert to numpy (single copy only)
# ---------------------------
X = df.to_numpy(dtype=np.float32, copy=True)

# ---------------------------
# Transpose → samples × genes
# ---------------------------
X = X.T  # (57, 22385)

print(f"Analysis matrix: {X.shape}")

# ---------------------------
# Mean centering (in-place safe style)
# ---------------------------
print("Centering data...")

mean = X.mean(axis=1, keepdims=True)
X -= mean  # in-place

# ---------------------------
# Standardization (safe)
# ---------------------------
std = X.std(axis=1, keepdims=True)

# prevent division by zero
std[std < 1e-8] = 1.0

X /= std  # in-place

# ---------------------------
# Correlation computation (core step)
# ---------------------------
print("Computing sample correlation...")

corr = (X @ X.T) / X.shape[1]

# ---------------------------
# Numerical stability fix (symmetry enforcement)
# ---------------------------
corr = (corr + corr.T) / 2.0

np.fill_diagonal(corr, 1.0)

# ---------------------------
# Convert to DataFrame
# ---------------------------
corr_df = pd.DataFrame(
    corr,
    index=df.columns,
    columns=df.columns
)

# ---------------------------
# Save output
# ---------------------------
out_path = "results/qc/sample_correlation.csv"
corr_df.to_csv(out_path)

print(f"Saved → {out_path}")

# ---------------------------
# Sanity check
# ---------------------------
print("Shape:", corr_df.shape)
print("Min:", corr_df.values.min())
print("Max:", corr_df.values.max())