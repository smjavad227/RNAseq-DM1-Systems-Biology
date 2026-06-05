"""
PHASE 15.4

TF + HUB GENE + THERAPEUTIC INTEGRATION

Input:
- TF_ranked.csv
- TF_hub_gene_edge_list.csv
- therapeutic_ranked_genes.csv

Output:
- DM1_FINAL_BIOLOGICAL_INTEGRATION.csv

Author:
DM1 Bulk RNA-seq Reanalysis Project
"""

import pandas as pd

# --------------------------------------------------
# Load files
# --------------------------------------------------

tf_ranked = pd.read_csv(
    "results/networks/TF_ranked.csv"
)

tf_edges = pd.read_csv(
    "results/networks/TF_hub_gene_edge_list.csv"
)

therapeutic = pd.read_csv(
    "results/networks/therapeutic_ranked_genes.csv"
)

# --------------------------------------------------
# Merge TF edges with therapeutic genes
# target = gene symbol
# --------------------------------------------------

merged = tf_edges.merge(
    therapeutic,
    left_on="target",
    right_on="gene_symbol",
    how="left"
)

# --------------------------------------------------
# Add TF ranking information
# --------------------------------------------------

merged = merged.merge(
    tf_ranked,
    on="TF",
    how="left"
)

# --------------------------------------------------
# Sort by therapeutic importance
# --------------------------------------------------

merged = merged.sort_values(
    by=["therapeutic_score", "target_count"],
    ascending=False
)

# --------------------------------------------------
# Save
# --------------------------------------------------

output_file = (
    "results/networks/"
    "DM1_FINAL_BIOLOGICAL_INTEGRATION.csv"
)

merged.to_csv(
    output_file,
    index=False
)

# --------------------------------------------------
# Preview
# --------------------------------------------------

print("\nDONE")
print("Rows:", len(merged))
print("\nTop records:\n")
print(
    merged[
        [
            "TF",
            "target",
            "therapeutic_score",
            "target_count"
        ]
    ].head(20)
)