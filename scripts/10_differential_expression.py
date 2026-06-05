import pandas as pd

from pydeseq2.dds import DeseqDataSet
from pydeseq2.ds import DeseqStats

print("Loading counts...")

counts = pd.read_csv(
    "data/processed/filtered_counts.csv",
    index_col=0
).T

print("Counts shape:", counts.shape)

print("Loading metadata...")

metadata = pd.read_csv(
    "metadata/dm1_tibialis_metadata.csv"
).set_index("sample")

metadata = metadata.loc[counts.index]

print("Metadata shape:", metadata.shape)

print(metadata["condition"].value_counts())

print("Creating DESeq2 dataset...")

dds = DeseqDataSet(
    counts=counts,
    metadata=metadata,
    design="~ condition",
    n_cpus=2
)

print("Running DESeq2...")

dds.deseq2()

print("Running statistical tests...")

stats = DeseqStats(
    dds,
    contrast=["condition", "DM1", "Control"]
)

stats.summary()

results_df = stats.results_df.copy()

results_df = results_df.sort_values(
    by="padj",
    ascending=True
)

out_file = "results/DEG_results.csv"

results_df.to_csv(out_file)

print(f"Saved → {out_file}")

sig = results_df[
    results_df["padj"] < 0.05
]

print()
print("Total genes:", len(results_df))
print("Significant genes (FDR < 0.05):", len(sig))