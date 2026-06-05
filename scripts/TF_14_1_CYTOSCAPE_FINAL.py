import pandas as pd

edges = pd.read_csv('results/networks/TF_hub_gene_edge_list.csv')

cyto = edges[['TF','target','mode']].copy()
cyto.columns = ['source','target','interaction']

cyto.to_csv(
    'results/networks/TF_network_CYTOSCAPE_FINAL.csv',
    index=False
)

print("CYTOSCAPE FILE READY")
print(cyto.head())