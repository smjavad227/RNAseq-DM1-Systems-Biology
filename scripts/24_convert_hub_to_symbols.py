# scripts/24_convert_hub_to_symbols.py

import pandas as pd

HUB_FILE = "results/networks/hub_genes_python.csv"
OUTPUT_FILE = "results/networks/hub_genes_final.csv"


def main():

    df = pd.read_csv(HUB_FILE)

    # extract ENSP ID
    df["ensp_id"] = df["node"].apply(lambda x: x.split(".")[-1])

    # STRING mapping file reuse (from earlier step)
    print("Loading STRING mapping...")

    # We reuse original mapping from step 21 indirectly:
    # (we re-query via STRING API is not needed here)

    import requests

    url = "https://version-11-5.string-db.org/api/json/get_string_ids"

    unique_ids = df["ensp_id"].tolist()

    r = requests.post(url, data={
        "identifiers": "%0d".join(unique_ids),
        "species": 9606
    })

    mapping = r.json()

    map_dict = {}

    for item in mapping:
        if "stringId" in item and "preferredName" in item:
            map_dict[item["stringId"].split(".")[-1]] = item["preferredName"]

    df["gene_symbol"] = df["node"].apply(
        lambda x: map_dict.get(x.split(".")[-1], x)
    )

    df = df.sort_values("hub_score", ascending=False)

    df.to_csv(OUTPUT_FILE, index=False)

    print("Saved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()