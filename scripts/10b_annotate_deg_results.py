import pandas as pd

print("Loading DEG results...")

deg = pd.read_csv(
    "results/DEG_results.csv"
)

print("Loading annotation...")

ann = pd.read_csv(
    "data/processed/annotated_counts.csv",
    usecols=["GeneID", "Symbol", "Description"]
)

print("Merging...")

deg["GeneID"] = deg["GeneID"].astype(str)
ann["GeneID"] = ann["GeneID"].astype(str)

deg_annot = deg.merge(
    ann,
    on="GeneID",
    how="left"
)

cols = [
    "GeneID",
    "Symbol",
    "Description",
    "baseMean",
    "log2FoldChange",
    "lfcSE",
    "stat",
    "pvalue",
    "padj"
]

deg_annot = deg_annot[cols]

out_file = "results/DEG_results_annotated.csv"

deg_annot.to_csv(
    out_file,
    index=False
)

print(f"Saved -> {out_file}")

print()
print("Rows:", len(deg_annot))
print("Annotated symbols:", deg_annot["Symbol"].notna().sum())