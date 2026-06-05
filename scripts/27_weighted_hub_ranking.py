# ================================
# SCRIPT 27 (FINAL FIXED)
# Weighted Hub Gene Ranking
# SET-BASED VERSION (NO MERGE BUGS)
# ================================

import pandas as pd
from pathlib import Path

base = Path(r"E:\RNAseq_DM1_Project\results\networks")

# -------------------------------
# LOAD CLEAN GENE SETS
# -------------------------------
def load_set(file):
    df = pd.read_csv(base / file)
    return set(df["gene"].astype(str).str.upper().str.strip())

mcc        = load_set("MCC_top20_clean.csv")
degree     = load_set("Degree_top20_clean.csv")
bottleneck = load_set("Bottleneck_top20_clean.csv")
epc        = load_set("EPC_top20_clean.csv")

# -------------------------------
# WEIGHTED SCORING (set-based)
# -------------------------------
all_genes = set().union(mcc, degree, bottleneck, epc)

scores = []

for g in all_genes:
    score = 0
    
    if g in degree:
        score += 0.40
    if g in epc:
        score += 0.30
    if g in bottleneck:
        score += 0.20
    if g in mcc:
        score += 0.10
    
    support = sum([
        g in mcc,
        g in degree,
        g in bottleneck,
        g in epc
    ])
    
    scores.append((g, score, support))

# -------------------------------
# CREATE DATAFRAME
# -------------------------------
df = pd.DataFrame(scores, columns=["gene", "final_score", "support_count"])

# -------------------------------
# SORT
# -------------------------------
df = df.sort_values("final_score", ascending=False)

# -------------------------------
# TOP HUBS
# -------------------------------
top_n = 30
top = df.head(top_n)

# -------------------------------
# SAVE
# -------------------------------
out = base / "final_weighted_hub_genes.csv"
top.to_csv(out, index=False)

# -------------------------------
# REPORT
# -------------------------------
print("PHASE 11.9 COMPLETED (FINAL FIXED)")
print("Total genes:", len(df))
print("Top hubs:", len(top))
print("Saved:", out)