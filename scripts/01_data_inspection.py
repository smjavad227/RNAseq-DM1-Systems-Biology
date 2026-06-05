import pandas as pd

counts_file = r"E:\RNAseq_DM1_Project\data\raw\GSE86356_raw_counts_GRCh38.p13_NCBI.tsv.gz"

print("=" * 80)
print("Loading count matrix...")
print("=" * 80)

counts = pd.read_csv(counts_file, sep="\t", compression="gzip")

print("\nShape:")
print(counts.shape)

print("\nColumns:")
print(counts.columns.tolist()[:10])

print("\nFirst 5 rows:")
print(counts.head())

print("\nMissing values:")
print(counts.isnull().sum().sum())

print("\nData types:")
print(counts.dtypes.head())

print("\nDone.")