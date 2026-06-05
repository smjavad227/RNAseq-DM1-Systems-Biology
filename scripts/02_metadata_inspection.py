import gzip

metadata_file = r"E:\RNAseq_DM1_Project\metadata\GSE86356_series_matrix.txt.gz"

print("=" * 80)
print("METADATA KEY LINES")
print("=" * 80)

keywords = [
    "title",
    "source_name",
    "characteristics"
]

with gzip.open(metadata_file, "rt", encoding="utf-8", errors="ignore") as f:
    for line in f:
        low = line.lower()
        if any(k in low for k in keywords):
            print(line.strip())