#!/usr/bin/env python3

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import gseapy as gp
import numpy as np

DEG_FILE = "results/DEG_results_annotated.csv"

RESULT_DIR = Path("results/enrichment")
FIGURE_DIR = Path("figures/enrichment")

RESULT_DIR.mkdir(parents=True, exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

OUT_CSV = RESULT_DIR / "reactome_results.csv"
OUT_FIG = FIGURE_DIR / "reactome_top20.png"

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

print("\nRunning Reactome enrichment...")

enr = gp.enrichr(
    gene_list=genes,
    gene_sets="Reactome_2022",
    organism="human",
    outdir=None
)

res = enr.results

print("Reactome pathways found:", len(res))

res.to_csv(
    OUT_CSV,
    index=False
)

print("\nSaved:")
print(OUT_CSV)

top10 = (
    res
    .sort_values("Adjusted P-value")
    .head(10)
)

print("\nTop 10 Reactome pathways:\n")

for _, row in top10.iterrows():
    print(
        f"{row['Term']} | FDR={row['Adjusted P-value']:.3e}"
    )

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
plt.ylabel("Reactome Pathway")

plt.title(
    "Top 20 Reactome Pathways\nDM1 Significant Genes"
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