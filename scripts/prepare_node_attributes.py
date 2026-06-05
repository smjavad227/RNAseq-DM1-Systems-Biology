import pandas as pd

# Correct full path
file_path = r"E:\RNAseq_DM1_Project\results\networks\TF_network_CYTOSCAPE_FINAL.csv"

df = pd.read_csv(file_path)

# Extract TFs and genes
tf_nodes = set(df["source"].astype(str).str.strip().unique())
gene_nodes = set(df["target"].astype(str).str.strip().unique())

all_nodes = sorted(tf_nodes.union(gene_nodes))

nodes = pd.DataFrame(all_nodes, columns=["name"])

nodes["type"] = "Gene"
nodes.loc[nodes["name"].isin(tf_nodes), "type"] = "TF"

nodes["name"] = nodes["name"].str.strip()

output_path = r"E:\RNAseq_DM1_Project\results\networks\node_attributes.csv"
nodes.to_csv(output_path, index=False)

print("DONE:", output_path)