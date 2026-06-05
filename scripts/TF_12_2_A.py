import pandas as pd

# Load TRRUST database
df = pd.read_csv(
    'data/regulatory/trrust_rawdata.human.tsv',
    sep='\t',
    header=None
)

df.columns = ['TF', 'target', 'mode', 'pmid']

# Hub genes (final core set)
hub_genes = [
    'SNAP25', 'CDH1', 'MKI67',
    'NRXN1', 'BDNF', 'GRIA1', 'NCAM1'
]

# Filter interactions
filtered = df[df['target'].isin(hub_genes)].copy()

# Save edge list
filtered[['TF', 'target', 'mode']].to_csv(
    'results/networks/TF_hub_gene_edge_list.csv',
    index=False
)

# TF summary table
tf_summary = filtered['TF'].value_counts().reset_index()
tf_summary.columns = ['TF', 'target_count']

tf_summary.to_csv(
    'results/networks/TF_summary_table.csv',
    index=False
)

print("TF NETWORK COMPLETED")
print("Edges:", len(filtered))
print("Unique TFs:", filtered['TF'].nunique())
print(tf_summary.head(10))