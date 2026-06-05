# ================================
# SCRIPT 25
# CytoHubba Results Standardization
# ================================

import pandas as pd
from pathlib import Path

# -------------------------------
# Paths
# -------------------------------
base = Path(r"E:\RNAseq_DM1_Project\results\networks")

files = {
    "MCC": "string_network_raw.tsv_MCC_top20 default node.csv",
    "Degree": "string_network_raw.tsv_Degree_top20 default node.csv",
    "Bottleneck": "string_network_raw.tsv_BottleNeck_top20 default node.csv",
    "EPC": "string_network_raw.tsv_EPC_top20 default node.csv",
}

# -------------------------------
# Helper: extract gene column safely
# -------------------------------
def extract_genes(df):
    for col in df.columns:
        if col.lower() in ["name", "node", "gene", "genes", "shared name"]:
            return df[col].dropna().astype(str).str.upper().str.strip()
    
    return df.iloc[:, 0].dropna().astype(str).str.upper().str.strip()

# -------------------------------
# Process each file
# -------------------------------
for label, fname in files.items():
    
    path = base / fname
    df = pd.read_csv(path)
    
    genes = extract_genes(df)
    
    out = pd.DataFrame({
        "gene": sorted(set(genes))
    })
    
    out_path = base / f"{label}_top20_clean.csv"
    out.to_csv(out_path, index=False)
    
    print(f"[OK] {label} → {len(out)} genes saved")