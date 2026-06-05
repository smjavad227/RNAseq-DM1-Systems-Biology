# ================================
# SCRIPT 26B
# CytoHubba Hub Overlap Diagnostics
# ================================

import pandas as pd
from pathlib import Path
from itertools import combinations

base = Path(r"E:\RNAseq_DM1_Project\results\networks")

# -------------------------------
# Load clean CytoHubba sets
# -------------------------------
def load_set(file):
    df = pd.read_csv(base / file)
    return set(df["gene"].astype(str).str.upper().str.strip())

mcc        = load_set("MCC_top20_clean.csv")
degree     = load_set("Degree_top20_clean.csv")
bottleneck = load_set("Bottleneck_top20_clean.csv")
epc        = load_set("EPC_top20_clean.csv")

methods = {
    "MCC": mcc,
    "Degree": degree,
    "Bottleneck": bottleneck,
    "EPC": epc,
}

# -------------------------------
# Overlap Matrix (intersection size)
# -------------------------------
print("\n=== PAIRWISE OVERLAP (Intersection Counts) ===\n")

for (a_name, a_set), (b_name, b_set) in combinations(methods.items(), 2):
    overlap = len(a_set & b_set)
    print(f"{a_name} ∩ {b_name}: {overlap}")

# -------------------------------
# Jaccard Similarity Matrix
# -------------------------------
print("\n=== JACCARD SIMILARITY ===\n")

for (a_name, a_set), (b_name, b_set) in combinations(methods.items(), 2):
    jaccard = len(a_set & b_set) / len(a_set | b_set)
    print(f"{a_name} vs {b_name}: {jaccard:.3f}")

# -------------------------------
# Support distribution
# -------------------------------
all_genes = set().union(*methods.values())

support = {}

for g in all_genes:
    support[g] = sum([g in s for s in methods.values()])

df_support = pd.DataFrame({
    "gene": list(support.keys()),
    "support_count": list(support.values())
})

print("\n=== SUPPORT DISTRIBUTION ===")
print(df_support["support_count"].value_counts().sort_index())

# -------------------------------
# Top shared genes
# -------------------------------
top_shared = df_support[df_support["support_count"] >= 3] \
    .sort_values("support_count", ascending=False)

out_path = base / "cytohubba_overlap_diagnostics.csv"
top_shared.to_csv(out_path, index=False)

print("\nSaved:", out_path)