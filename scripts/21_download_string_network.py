# scripts/21_download_string_network.py

import requests
import pandas as pd
import time

INPUT_FILE = "results/networks/string_input_genes.txt"
OUTPUT_FILE = "results/networks/string_network_raw.tsv"

BASE_URL = "https://version-11-5.string-db.org/api"


# -----------------------------
# STEP 1: SYMBOL → STRING IDs
# -----------------------------
def get_string_ids(genes):
    url = f"{BASE_URL}/json/get_string_ids"

    params = {
        "identifiers": "%0d".join(genes),
        "species": 9606
    }

    r = requests.post(url, data=params)

    if r.status_code != 200:
        print("STRING ID mapping error:", r.status_code)
        return []

    return r.json()


# -----------------------------
# STEP 2: NETWORK
# -----------------------------
def get_network(string_ids):

    url = f"{BASE_URL}/json/network"

    params = {
        "identifiers": "%0d".join(string_ids),
        "species": 9606,
        "required_score": 400
    }

    r = requests.post(url, data=params)

    if r.status_code != 200:
        print("Network error:", r.status_code)
        return []

    return r.json()


def load_genes(path):
    with open(path, "r") as f:
        return [x.strip() for x in f if x.strip()]


def main():

    print("Loading genes...")
    genes = load_genes(INPUT_FILE)

    print("Total genes:", len(genes))

    print("\nMapping to STRING IDs...")
    mapping = get_string_ids(genes)

    string_ids = [x["stringId"] for x in mapping if "stringId" in x]

    print("Mapped STRING IDs:", len(string_ids))

    print("\nFetching network...")

    network = get_network(string_ids)

    print("Interactions:", len(network))

    df = pd.DataFrame(network)

    df.to_csv(OUTPUT_FILE, sep="\t", index=False)

    print("Saved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()