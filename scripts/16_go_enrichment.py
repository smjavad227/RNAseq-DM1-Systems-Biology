#!/usr/bin/env python3

"""
16_go_enrichment.py

GO Biological Process enrichment analysis
for significant DM1 genes.

Input:
    results/DEG_results_annotated.csv

Outputs:
    results/enrichment/go_bp_results.csv
    figures/enrichment/go_bp_top20.png
"""

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import gseapy as gp

# =====================================================
# Paths
# =====================================================

DEG_FILE = "results/DEG_results_annotated.csv"

RESULT_DIR = Path("results/enrichment")
FIGURE_DIR = Path("figures/enrichment")

RESULT_DIR.mkdir(parents=True, exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

GO_RESULT_FILE = RESULT_DIR / "go_bp_results.csv"
GO_FIGURE_FILE = FIGURE_DIR / "go_bp_top20.png"

# =====================================================
# Load DEG table
# =====================================================

print("Loading DEG results...")

df = pd.read_csv(DEG_FILE)

print("Shape:", df.shape)

# =====================================================
# Significant genes
# =====================================================

sig = df[
    (df["padj"] < 0.05)
].copy()

print(f"Significant genes: {len(sig):,}")

# =====================================================
# Extract symbols
# =====================================================

genes = (
    sig["Symbol"]
    .dropna()
    .astype(str)
)

genes = [
    g.strip()
    for g in genes
    if g.strip() != ""
]

genes = list(set(genes))

print(f"Unique symbols: {len(genes):,}")

# =====================================================
# Enrichr GO BP
# =====================================================

print("\nRunning GO Biological Process enrichment...")

enr = gp.enrichr(
    gene_list=genes,
    gene_sets="GO_Biological_Process_2023",
    organism="human",
    outdir=None,
)

results = enr.results

print("GO terms found:", len(results))

# =====================================================
# Save table
# =====================================================

results.to_csv(
    GO_RESULT_FILE,
    index=False
)

print("\nSaved:")
print(GO_RESULT_FILE)

# =====================================================
# Plot top 20 terms
# =====================================================

top = (
    results
    .sort_values("Adjusted P-value")
    .head(20)
    .copy()
)

top = top.iloc[::-1]

plt.figure(figsize=(12, 8))

plt.barh(
    top["Term"],
    -top["Adjusted P-value"].apply(lambda x: __import__("math").log10(x))
)

plt.xlabel("-log10 Adjusted P-value")
plt.ylabel("GO Biological Process")

plt.title(
    "Top 20 GO Biological Process Terms\nDM1 Significant Genes"
)

plt.tight_layout()

plt.savefig(
    GO_FIGURE_FILE,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nFigure saved:")
print(GO_FIGURE_FILE)

print("\nDONE")