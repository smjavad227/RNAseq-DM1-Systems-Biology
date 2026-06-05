#!/usr/bin/env python3

"""
12_ma_plot.py

Generate MA Plot for DM1 differential expression analysis.

Input:
    results/DEG_results_annotated.csv

Output:
    figures/dge/ma_plot.png
"""

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# =====================================================
# Configuration
# =====================================================

INPUT_FILE = "results/DEG_results_annotated.csv"

OUTPUT_DIR = Path("figures/dge")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "ma_plot.png"

PADJ_CUTOFF = 0.05

# =====================================================
# Load data
# =====================================================

print("Loading DEG results...")

df = pd.read_csv(INPUT_FILE)

print(f"Shape: {df.shape}")

required_cols = [
    "baseMean",
    "log2FoldChange",
    "padj"
]

missing = [c for c in required_cols if c not in df.columns]

if missing:
    raise ValueError(
        f"Missing columns: {missing}"
    )

# =====================================================
# Clean
# =====================================================

df = df.dropna(
    subset=["baseMean", "log2FoldChange", "padj"]
).copy()

df = df[df["baseMean"] > 0]

print(f"Genes after filtering: {len(df):,}")

# =====================================================
# Classification
# =====================================================

df["Category"] = np.where(
    df["padj"] < PADJ_CUTOFF,
    "Significant",
    "Not Significant"
)

# =====================================================
# Transform mean expression
# =====================================================

df["log10_baseMean"] = np.log10(df["baseMean"])

# =====================================================
# Counts
# =====================================================

n_sig = (df["Category"] == "Significant").sum()
n_nonsig = (df["Category"] == "Not Significant").sum()

print(f"Significant genes: {n_sig:,}")
print(f"Non-significant genes: {n_nonsig:,}")

# =====================================================
# Plot
# =====================================================

plt.figure(figsize=(10, 8))

ns = df[df["Category"] == "Not Significant"]
sig = df[df["Category"] == "Significant"]

plt.scatter(
    ns["log10_baseMean"],
    ns["log2FoldChange"],
    s=8,
    alpha=0.30,
    label=f"Not Significant ({n_nonsig:,})"
)

plt.scatter(
    sig["log10_baseMean"],
    sig["log2FoldChange"],
    s=10,
    alpha=0.75,
    label=f"Significant ({n_sig:,})"
)

plt.axhline(
    0,
    linestyle="--"
)

plt.xlabel("log10(Base Mean Expression)")
plt.ylabel("log2 Fold Change")

plt.title(
    "DM1 vs Control MA Plot"
)

plt.legend()

plt.tight_layout()

plt.savefig(
    OUTPUT_FILE,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nMA plot saved:")
print(OUTPUT_FILE)