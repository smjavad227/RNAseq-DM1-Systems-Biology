import pandas as pd
import requests

genes = [
    "PREPL",
    "SLC3A1",
    "LMO7",
    "PEG10",
    "ERBB3",
    "FST",
    "PKP2",
    "FHOD1"
]

identifiers = "%0d".join(genes)

url = (
    "https://string-db.org/api/tsv/network?"
    f"identifiers={identifiers}"
    "&species=9606"
    "&required_score=700"
    "&caller_identity=RNAseq_DM1_Project"
)

print("Querying STRING...")

r = requests.get(url, timeout=60)

print("Status code:", r.status_code)

with open(
    "results/networks/string_test.tsv",
    "w",
    encoding="utf-8"
) as f:
    f.write(r.text)

print("Saved:")
print("results/networks/string_test.tsv")

print("\nPreview:\n")
print("\n".join(r.text.splitlines()[:10]))