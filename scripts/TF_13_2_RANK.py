import pandas as pd

tf = pd.read_csv('results/networks/TF_summary_table.csv')

tf_sorted = tf.sort_values('target_count', ascending=False)

tf_sorted.to_csv(
    'results/networks/TF_ranked.csv',
    index=False
)

print(tf_sorted.head(10))