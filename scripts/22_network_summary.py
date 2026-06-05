# scripts/22_network_summary.py

import pandas as pd
import networkx as nx

INPUT_FILE = "results/networks/string_network_raw.tsv"
OUTPUT_FILE = "results/networks/network_summary.txt"


def main():

    print("Loading network...")

    df = pd.read_csv(INPUT_FILE, sep="\t")

    print("Columns:", df.columns.tolist())

    # STRING format columns
    a = "stringId_A"
    b = "stringId_B"

    print("Building graph...")

    G = nx.from_pandas_edgelist(df, a, b)

    nodes = G.number_of_nodes()
    edges = G.number_of_edges()
    density = nx.density(G)

    components = nx.connected_components(G)
    largest_cc = max(components, key=len)

    lcc_size = len(largest_cc)

    summary = f"""
NETWORK SUMMARY (STRING PPI)

Nodes: {nodes}
Edges: {edges}
Density: {density:.5f}

Largest Connected Component:
{lcc_size} nodes
({lcc_size/nodes*100:.2f}% of network)
"""

    print(summary)

    with open(OUTPUT_FILE, "w") as f:
        f.write(summary)

    print("Saved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()