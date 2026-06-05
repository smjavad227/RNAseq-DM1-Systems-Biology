import pandas as pd

# load raw TF network
edges = pd.read_csv('results/networks/TF_hub_gene_edge_list.csv')

# strict format (publication-grade)
edges_std = edges[['TF','target','mode']].copy()

edges_std.columns = ['source','target','interaction']

# save standardized network
edges_std.to_csv(
    'results/networks/TF_network_standard.csv',
    index=False
)

print("STANDARD NETWORK READY")
print(edges_std.shape)
print(edges_std.head())