# scripts/23_hub_gene_analysis.py

import pandas as pd
import networkx as nx

INPUT_FILE = "results/networks/string_network_raw.tsv"
OUTPUT_FILE = "results/networks/hub_genes_python.csv"


def main():

    print("Loading network...")

    df = pd.read_csv(INPUT_FILE, sep="\t")

    G = nx.from_pandas_edgelist(
        df,
        source="stringId_A",
        target="stringId_B"
    )

    print("Nodes:", G.number_of_nodes())
    print("Edges:", G.number_of_edges())

    # -----------------------
    # Centrality measures
    # -----------------------

    print("Calculating degree centrality...")
    degree_dict = dict(G.degree())

    print("Calculating betweenness centrality...")
    betweenness_dict = nx.betweenness_centrality(G)

    print("Calculating closeness centrality...")
    closeness_dict = nx.closeness_centrality(G)

    # -----------------------
    # Build dataframe
    # -----------------------

    df_hub = pd.DataFrame({
        "node": list(degree_dict.keys()),
        "degree": list(degree_dict.values()),
        "betweenness": [betweenness_dict[n] for n in degree_dict.keys()],
        "closeness": [closeness_dict[n] for n in degree_dict.keys()]
    })

    # normalize degree
    df_hub["degree_norm"] = df_hub["degree"] / df_hub["degree"].max()

    # composite score (robust hub metric)
    df_hub["hub_score"] = (
        df_hub["degree_norm"] * 0.5 +
        df_hub["betweenness"] * 0.3 +
        df_hub["closeness"] * 0.2
    )

    # sort
    df_hub = df_hub.sort_values("hub_score", ascending=False)

    # top hubs
    top_hubs = df_hub.head(50)

    print("\nTop 10 Hub Genes:")
    print(top_hubs.head(10))

    # save
    df_hub.to_csv(OUTPUT_FILE, index=False)

    print("\nSaved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()