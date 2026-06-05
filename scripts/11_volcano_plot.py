#!/usr/bin/env python3

"""
11_volcano_plot.py

Generate volcano plot for DM1 differential expression analysis.

Input:
    results/DEG_results_annotated.csv

Output:
    figures/dge/volcano_plot.png

Criteria:
    padj < 0.05
    |log2FC| > 1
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

OUTPUT_FILE = OUTPUT_DIR / "volcano_plot.png"

FC_CUTOFF = 1.0
PADJ_CUTOFF = 0.05


# =====================================================
# Load data
# =====================================================

print("Loading DEG results...")

df = pd.read_csv(INPUT_FILE)

print(f"Shape: {df.shape}")

required_columns = [
    "log2FoldChange",
    "padj"
]

missing = [
    col for col in required_columns
    if col not in df.columns
]

if missing:
    raise ValueError(
        f"Missing required columns: {missing}"
    )


# =====================================================
# Clean data
# =====================================================

df = df.dropna(
    subset=["log2FoldChange", "padj"]
).copy()

# avoid -log10(0)
df["padj"] = df["padj"].clip(lower=1e-300)

print(f"Genes after NA removal: {len(df):,}")


# =====================================================
# Classification
# =====================================================

df["Category"] = "Not Significant"

df.loc[
    (df["padj"] < PADJ_CUTOFF)
    & (df["log2FoldChange"] > FC_CUTOFF),
    "Category"
] = "Up"

df.loc[
    (df["padj"] < PADJ_CUTOFF)
    & (df["log2FoldChange"] < -FC_CUTOFF),
    "Category"
] = "Down"


# =====================================================
# Statistics
# =====================================================

df["minus_log10_padj"] = -np.log10(df["padj"])

n_up = (df["Category"] == "Up").sum()
n_down = (df["Category"] == "Down").sum()
n_ns = (df["Category"] == "Not Significant").sum()

print(f"Upregulated:   {n_up:,}")
print(f"Downregulated: {n_down:,}")
print(f"Not significant: {n_ns:,}")


# =====================================================
# Plot
# =====================================================

plt.figure(figsize=(10, 8))

ns = df[df["Category"] == "Not Significant"]
up = df[df["Category"] == "Up"]
down = df[df["Category"] == "Down"]

plt.scatter(
    ns["log2FoldChange"],
    ns["minus_log10_padj"],
    s=8,
    alpha=0.35,
    label=f"Not Significant ({n_ns:,})"
)

plt.scatter(
    up["log2FoldChange"],
    up["minus_log10_padj"],
    s=10,
    label=f"Up ({n_up:,})"
)

plt.scatter(
    down["log2FoldChange"],
    down["minus_log10_padj"],
    s=10,
    label=f"Down ({n_down:,})"
)

plt.axvline(
    FC_CUTOFF,
    linestyle="--"
)

plt.axvline(
    -FC_CUTOFF,
    linestyle="--"
)

plt.axhline(
    -np.log10(PADJ_CUTOFF),
    linestyle="--"
)

plt.xlabel("log2 Fold Change")
plt.ylabel("-log10 Adjusted P-value")

plt.title(
    "DM1 vs Control Volcano Plot"
)

plt.legend()

plt.tight_layout()

plt.savefig(
    OUTPUT_FILE,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print(f"\nVolcano plot saved:")
print(OUTPUT_FILE)