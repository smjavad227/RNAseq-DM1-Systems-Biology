#!/usr/bin/env python3

"""
13_top20_upregulated.py

Extract top 20 upregulated genes.

Input:
    results/DEG_results_annotated.csv

Output:
    results/dge/top20_upregulated.csv
"""

from pathlib import Path
import pandas as pd

# =====================================================
# Configuration
# =====================================================

INPUT_FILE = "results/DEG_results_annotated.csv"

OUTPUT_DIR = Path("results/dge")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "top20_upregulated.csv"

PADJ_CUTOFF = 0.05
LOG2FC_CUTOFF = 1.0

# =====================================================
# Load
# =====================================================

print("Loading DEG results...")

df = pd.read_csv(INPUT_FILE)

print(f"Shape: {df.shape}")

# =====================================================
# Clean
# =====================================================

required_cols = ["log2FoldChange", "padj"]

missing = [c for c in required_cols if c not in df.columns]

if missing:
    raise ValueError(f"Missing columns: {missing}")

df = df.dropna(
    subset=["log2FoldChange", "padj"]
).copy()

# =====================================================
# Select upregulated genes
# =====================================================

up = df[
    (df["padj"] < PADJ_CUTOFF)
    & (df["log2FoldChange"] > LOG2FC_CUTOFF)
].copy()

print(f"Upregulated genes: {len(up):,}")

# =====================================================
# Sort
# =====================================================

up = up.sort_values(
    by="log2FoldChange",
    ascending=False
)

top20 = up.head(20)

# =====================================================
# Save
# =====================================================

top20.to_csv(
    OUTPUT_FILE,
    index=False
)

print("\nSaved:")
print(OUTPUT_FILE)

print("\nTop 20 preview:")

preview_cols = [
    c for c in [
        "Symbol",
        "log2FoldChange",
        "padj"
    ]
    if c in top20.columns
]

print(
    top20[preview_cols].head()
)