# ================================
# SCRIPT 26 (FIXED)
# PHASE 11.8 — Consensus Hub Genes
# Schema-aware version
# ================================

import pandas as pd
from pathlib import Path
from collections import Counter

base = Path(r"E:\RNAseq_DM1_Project\results\networks")

# -------------------------------
# LOAD FUNCTIONS
# -------------------------------

def load_gene_column(file, col):
    df = pd.read_csv(base / file)
    return set(df[col].dropna().astype(str).str.upper().str.strip())

# -------------------------------
# HUB SOURCES
# -------------------------------

# STRING-based Python hub (no gene symbol → skip or treat separately)
python_nodes = pd.read_csv(base / "hub_genes_python.csv")["node"].astype(str)

# CytoHubba final already has gene symbols
cyto_genes = pd.read_csv(base / "hub_genes_final.csv")["gene_symbol"]

mcc = load_gene_column("MCC_top20_clean.csv", "gene")
degree = load_gene_column("Degree_top20_clean.csv", "gene")
bottleneck = load_gene_column("Bottleneck_top20_clean.csv", "gene")
epc = load_gene_column("EPC_top20_clean.csv", "gene")

# -------------------------------
# CLEANING
# -------------------------------

python_set = set()  # ❗ cannot mix ENSP with gene symbols safely here

cyto_set = set(map(str.upper, cyto_genes.dropna().astype(str)))

sets = {
    "cyto": cyto_set,
    "mcc": mcc,
    "degree": degree,
    "bottleneck": bottleneck,
    "epc": epc,
}

# -------------------------------
# STRICT consensus (CytoHubba only)
# -------------------------------
strict = set.intersection(
    sets["cyto"],
    sets["mcc"],
    sets["degree"],
    sets["bottleneck"],
    sets["epc"]
)

# -------------------------------
# RELAXED (≥3 sets)
# -------------------------------
all_genes = set().union(*sets.values())
counter = Counter()

for g in all_genes:
    for s in sets.values():
        if g in s:
            counter[g] += 1

relaxed = {g for g, c in counter.items() if c >= 3}

# -------------------------------
# OUTPUT
# -------------------------------
df = pd.DataFrame({
    "gene": sorted(relaxed),
    "support_count": [counter[g] for g in sorted(relaxed)],
    "strict_membership": [g in strict for g in sorted(relaxed)]
})

out = base / "final_consensus_hub_genes.csv"
df.to_csv(out, index=False)

# -------------------------------
# REPORT
# -------------------------------
print("PHASE 11.8 FIXED VERSION DONE")
print("STRICT genes:", len(strict))
print("RELAXED genes:", len(relaxed))
print("Saved:", out)