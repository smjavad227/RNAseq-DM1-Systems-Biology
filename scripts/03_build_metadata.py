import gzip
import re
import pandas as pd

matrix_file = "metadata/GSE86356_series_matrix.txt.gz"

with gzip.open(matrix_file, "rt") as f:
    lines = f.readlines()

titles = None
disease = None
tissue = None

for line in lines:

    if line.startswith("!Sample_geo_accession"):
        accessions = re.findall(r"GSM\d+", line)

    elif line.startswith("!Sample_title"):
        titles = re.findall(r'"([^"]+)"', line)

    elif "disease classification:" in line:
        disease = re.findall(
            r'disease classification: ([^"]+)',
            line
        )

    elif "tissue:" in line:
        tissue = re.findall(
            r'tissue: ([^"]+)',
            line
        )

metadata = pd.DataFrame({
    "sample": accessions,
    "title": titles,
    "disease": disease,
    "tissue": tissue
})

metadata.to_csv(
    "metadata/sample_metadata.csv",
    index=False
)

print(metadata.head())
print()
print(metadata["disease"].value_counts())
print()
print(metadata["tissue"].value_counts())