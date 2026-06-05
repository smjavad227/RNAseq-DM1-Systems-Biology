#!/usr/bin/env python3

"""
14_top20_downregulated.py

Extract top 20 downregulated genes.

Input:
    results/DEG_results_annotated.csv

Output:
    results/dge/top20_downregulated.csv
"""

from pathlib import Path
import pandas as pd

# =====================================================
# Configuration
# =====================================================

INPUT_FILE = "results/DEG_results_annotated.csv"

OUTPUT_DIR = Path("results/dge")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "top20_downregulated.csv"

PADJ_CUTOFF = 0.05
LOG2FC_CUTOFF = -1.0

# =====================================================
# Load
# =====================================================

print("Loading DEG results...")

df = pd.read_csv(INPUT_FILE)

print(f"Shape: {df.shape}")

# =====================================================
# Validation
# =====================================================

required_cols = ["log2FoldChange", "padj"]

missing = [c for c in required_cols if c not in df.columns]

if missing:
    raise ValueError(f"Missing columns: {missing}")

# =====================================================
# Clean
# =====================================================

df = df.dropna(
    subset=["log2FoldChange", "padj"]
).copy()

# =====================================================
# Select downregulated genes
# =====================================================

down = df[
    (df["padj"] < PADJ_CUTOFF)
    & (df["log2FoldChange"] < LOG2FC_CUTOFF)
].copy()

print(f"Downregulated genes: {len(down):,}")

# =====================================================
# Sort
# =====================================================

down = down.sort_values(
    by="log2FoldChange",
    ascending=True
)

top20 = down.head(20)

# =====================================================
# Save
# =====================================================

top20.to_csv(
    OUTPUT_FILE,
    index=False
)

print("\nSaved:")
print(OUTPUT_FILE)

preview_cols = [
    c for c in [
        "Symbol",
        "log2FoldChange",
        "padj"
    ]
    if c in top20.columns
]

print("\nTop 20 preview:")

print(
    top20[preview_cols].head()
)