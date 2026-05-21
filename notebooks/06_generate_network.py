import pandas as pd
import os

print("🕸️ Building Regulatory Network for Top 20 Biomarkers...")

# 1. Load the data
mrna = pd.read_csv('data/processed/mrna_final.csv', index_col=0)
top_20_df = pd.read_csv('results/top_20_biomarkers.csv')
top_genes = top_20_df['Gene'].tolist()

# 2. Extract only the Top 20 genes from the big 243k list
top_mrna_data = mrna.loc[top_genes].T

# 3. Calculate Correlations (How much genes change together)
# This creates the "Edges" (connections) for Cytoscape
corr_matrix = top_mrna_data.corr()

# 4. Convert the matrix into a list of connections (Source -> Target)
edges = []
for i in range(len(corr_matrix.columns)):
    for j in range(i+1, len(corr_matrix.columns)):
        gene_a = corr_matrix.columns[i]
        gene_b = corr_matrix.columns[j]
        weight = corr_matrix.iloc[i, j]
        
        # Only keep strong connections (above 0.5 or below -0.5)
        if abs(weight) > 0.5:
            edges.append({'Source': gene_a, 'Target': gene_b, 'Weight': weight})

network_df = pd.DataFrame(edges)

# 5. Save for Cytoscape
os.makedirs('results', exist_ok=True)
network_df.to_csv('results/network_edges.csv', index=False)

print(f"✅ Network created with {len(network_df)} connections!")
print("📂 File saved to: results/network_edges.csv (Ready for Cytoscape)")