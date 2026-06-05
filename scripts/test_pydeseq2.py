import pandas as pd
from pydeseq2.dds import DeseqDataSet

print("Loading counts...")

counts = pd.read_csv(
    "data/processed/filtered_counts.csv",
    index_col=0
).T

print(counts.shape)

print("Loading metadata...")

metadata = pd.read_csv(
    "metadata/dm1_tibialis_metadata.csv"
).set_index("sample")

metadata = metadata.loc[counts.index]

print(metadata.shape)

print("Creating DESeq2 dataset...")

dds = DeseqDataSet(
    counts=counts,
    metadata=metadata,
    design="~ condition",
    n_cpus=2
)

print("SUCCESS")