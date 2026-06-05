#!/usr/bin/env python3

"""
19_string_gene_list.py

Prepare STRING input genes

Criteria:
padj < 0.05
|log2FC| > 1
"""

from pathlib import Path
import pandas as pd

# =====================================
# Paths
# =====================================

DEG_FILE = "results/DEG_results_annotated.csv"

OUT_DIR = Path("results/networks")
OUT_DIR.mkdir(parents=True, exist_ok=True)

OUT_FILE = OUT_DIR / "string_input_genes.txt"

# =====================================
# Load
# =====================================

print("Loading DEG table...")

df = pd.read_csv(DEG_FILE)

print("Shape:", df.shape)

# =====================================
# Filter
# =====================================

sig = df[
    (df["padj"] < 0.05) &
    (df["log2FoldChange"].abs() > 1)
].copy()

print(f"Selected genes: {len(sig):,}")

# =====================================
# Symbols
# =====================================

genes = (
    sig["Symbol"]
    .dropna()
    .astype(str)
    .str.strip()
)

genes = [g for g in genes if g != ""]

genes = sorted(set(genes))

print(f"Unique symbols: {len(genes):,}")

# =====================================
# Save
# =====================================

with open(OUT_FILE, "w") as f:
    for gene in genes:
        f.write(gene + "\n")

print("\nSaved:")
print(OUT_FILE)

print("\nDONE")