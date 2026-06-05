# ================================
# SCRIPT FIX 01
# Inspect hub gene file structure
# ================================

import pandas as pd
from pathlib import Path

base = Path(r"E:\RNAseq_DM1_Project\results\networks")

files = [
    "hub_genes_python.csv",
    "hub_genes_final.csv"
]

for f in files:
    df = pd.read_csv(base / f)
    print("\n========================")
    print(f"FILE: {f}")
    print("========================")
    print("COLUMNS:", df.columns.tolist())
    print(df.head())