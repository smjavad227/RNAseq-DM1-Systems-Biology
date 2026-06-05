#!/usr/bin/env python3

"""
15_top50_deg_heatmap.py

Memory-safe heatmap of Top 50 DEGs

Input:
    results/DEG_results_annotated.csv
    data/processed/normalized_counts.csv
    metadata/dm1_tibialis_metadata.csv

Output:
    figures/dge/top50_deg_heatmap.png
"""

from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =====================================================
# Configuration
# =====================================================

DEG_FILE = "results/DEG_results_annotated.csv"
COUNT_FILE = "data/processed/normalized_counts.csv"
META_FILE = "metadata/dm1_tibialis_metadata.csv"

OUT_DIR = Path("figures/dge")
OUT_DIR.mkdir(parents=True, exist_ok=True)

OUT_FILE = OUT_DIR / "top50_deg_heatmap.png"

TOP_N = 50

# =====================================================
# Load
# =====================================================

print("Loading DEG results...")
deg = pd.read_csv(DEG_FILE)

print("Loading normalized counts...")
counts = pd.read_csv(COUNT_FILE)

print("Loading metadata...")
meta = pd.read_csv(META_FILE)

print("DEG shape:", deg.shape)
print("Counts shape:", counts.shape)

# =====================================================
# Validation
# =====================================================

required_deg_cols = [
    "GeneID",
    "Symbol",
    "padj"
]

for col in required_deg_cols:
    if col not in deg.columns:
        raise ValueError(f"Missing column in DEG file: {col}")

if "GeneID" not in counts.columns:
    raise ValueError(
        "GeneID column missing in normalized counts"
    )

# =====================================================
# Top 50 genes
# =====================================================

deg = deg.dropna(subset=["padj"])

top50 = (
    deg
    .sort_values("padj", ascending=True)
    .head(TOP_N)
    .copy()
)

print(f"Selected top {TOP_N} genes")

gene_ids = top50["GeneID"].tolist()

# =====================================================
# Expression matrix
# =====================================================

expr = counts[
    counts["GeneID"].isin(gene_ids)
].copy()

print("Heatmap matrix shape:", expr.shape)

# keep order identical to DEG ranking

expr["GeneID"] = pd.Categorical(
    expr["GeneID"],
    categories=gene_ids,
    ordered=True
)

expr = expr.sort_values("GeneID")

# =====================================================
# Symbol labels
# =====================================================

gene_map = dict(
    zip(
        top50["GeneID"],
        top50["Symbol"]
    )
)

symbols = [
    gene_map[g]
    for g in expr["GeneID"]
]

# =====================================================
# Expression values only
# =====================================================

expr = expr.set_index("GeneID")

sample_cols = expr.columns.tolist()

expr = expr.astype(np.float32)

# =====================================================
# Z-score by gene
# =====================================================

expr_z = expr.sub(
    expr.mean(axis=1),
    axis=0
)

expr_z = expr_z.div(
    expr.std(axis=1),
    axis=0
)

expr_z = expr_z.fillna(0)

# =====================================================
# Order samples
# =====================================================

meta_cols = meta.columns.tolist()

print("Metadata columns:")
print(meta_cols)

sample_col = meta_cols[0]

condition_col = None

for col in meta_cols:
    if "condition" in col.lower():
        condition_col = col
        break

if condition_col is None:
    condition_col = meta_cols[1]

controls = meta.loc[
    meta[condition_col] == "Control",
    sample_col
].astype(str)

dm1 = meta.loc[
    meta[condition_col] == "DM1",
    sample_col
].astype(str)

ordered_samples = (
    controls.tolist()
    + dm1.tolist()
)

ordered_samples = [
    s for s in ordered_samples
    if s in expr_z.columns
]

expr_z = expr_z[ordered_samples]

# =====================================================
# Plot
# =====================================================

plt.figure(figsize=(14, 12))

im = plt.imshow(
    expr_z,
    aspect="auto"
)

plt.colorbar(
    im,
    label="Gene Z-score"
)

plt.yticks(
    range(len(symbols)),
    symbols,
    fontsize=7
)

plt.xticks(
    range(len(expr_z.columns)),
    expr_z.columns,
    rotation=90,
    fontsize=6
)

plt.title(
    "Top 50 Differentially Expressed Genes\nDM1 vs Control"
)

plt.tight_layout()

plt.savefig(
    OUT_FILE,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nSaved:")
print(OUT_FILE)