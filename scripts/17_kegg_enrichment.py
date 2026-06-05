#!/usr/bin/env python3

"""
17_kegg_enrichment.py

KEGG pathway enrichment
for significant DM1 genes
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import gseapy as gp
import numpy as np

# =====================================
# Paths
# =====================================

DEG_FILE = "results/DEG_results_annotated.csv"

RESULT_DIR = Path("results/enrichment")
FIGURE_DIR = Path("figures/enrichment")

RESULT_DIR.mkdir(parents=True, exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

OUT_CSV = RESULT_DIR / "kegg_results.csv"
OUT_FIG = FIGURE_DIR / "kegg_top20.png"

# =====================================
# Load DEG table
# =====================================

print("Loading DEG results...")

df = pd.read_csv(DEG_FILE)

sig = df[df["padj"] < 0.05].copy()

print(f"Significant genes: {len(sig):,}")

genes = (
    sig["Symbol"]
    .dropna()
    .astype(str)
    .str.strip()
)

genes = [g for g in genes if g != ""]
genes = list(set(genes))

print(f"Unique symbols: {len(genes):,}")

# =====================================
# KEGG Enrichment
# =====================================

print("\nRunning KEGG enrichment...")

enr = gp.enrichr(
    gene_list=genes,
    gene_sets="KEGG_2021_Human",
    organism="human",
    outdir=None
)

res = enr.results

print("KEGG pathways found:", len(res))

# =====================================
# Save results
# =====================================

res.to_csv(
    OUT_CSV,
    index=False
)

print("\nSaved:")
print(OUT_CSV)

# =====================================
# Show Top 10
# =====================================

top10 = (
    res
    .sort_values("Adjusted P-value")
    .head(10)
)

print("\nTop 10 KEGG pathways:\n")

for _, row in top10.iterrows():
    print(
        f"{row['Term']} | FDR={row['Adjusted P-value']:.3e}"
    )

# =====================================
# Plot Top20
# =====================================

top20 = (
    res
    .sort_values("Adjusted P-value")
    .head(20)
    .copy()
)

top20 = top20.iloc[::-1]

scores = -np.log10(top20["Adjusted P-value"])

plt.figure(figsize=(12,8))

plt.barh(
    top20["Term"],
    scores
)

plt.xlabel("-log10(FDR)")
plt.ylabel("KEGG Pathway")

plt.title(
    "Top 20 KEGG Pathways\nDM1 Significant Genes"
)

plt.tight_layout()

plt.savefig(
    OUT_FIG,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nFigure saved:")
print(OUT_FIG)

print("\nDONE")