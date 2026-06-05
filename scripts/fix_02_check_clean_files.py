# ================================
# SCRIPT FIX 02
# Check column integrity
# ================================

import pandas as pd
from pathlib import Path

base = Path(r"E:\RNAseq_DM1_Project\results\networks")

files = [
    "MCC_top20_clean.csv",
    "Degree_top20_clean.csv",
    "Bottleneck_top20_clean.csv",
    "EPC_top20_clean.csv"
]

for f in files:
    df = pd.read_csv(base / f)

    print("\n======================")
    print(f)
    print("======================")

    print("Columns:", df.columns.tolist())
    print("Shape:", df.shape)
    print("Duplicate columns:", df.columns[df.columns.duplicated()].tolist())
    print(df.head())