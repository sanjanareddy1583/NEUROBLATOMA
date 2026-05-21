import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

def run_eda():
    print("📊 Loading final aligned data...")
    mrna = pd.read_csv('data/processed/mrna_final.csv', index_col=0)
    meta = pd.read_csv('data/processed/metadata_final.csv')

    # Prepare data: Genes must be columns, Patients must be rows
    x = mrna.T 
    # Get the labels (High Risk: 1, Low Risk: 0)
    y = meta['high_risk'] 

    print("Scaling data and running PCA...")
    # 1. Scale data (StandardScaler is required for PCA)
    x_scaled = StandardScaler().fit_transform(x)

    # 2. Reduce to 2 Dimensions
    pca = PCA(n_components=2)
    pca_results = pca.fit_transform(x_scaled)

    # 3. Create a plotting table
    pca_df = pd.DataFrame(data=pca_results, columns=['PC1', 'PC2'])
    pca_df['Risk'] = y.values

    # 4. Plotting
    plt.figure(figsize=(10, 7))
    sns.scatterplot(x='PC1', y='PC2', hue='Risk', data=pca_df, palette='viridis', alpha=0.8)
    
    plt.title('Neuroblastoma mRNA: High-Risk vs Low-Risk Clustering')
    plt.xlabel(f'PC1 ({pca.explained_variance_ratio_[0]:.1%} variance)')
    plt.ylabel(f'PC2 ({pca.explained_variance_ratio_[1]:.1%} variance)')
    
    # Save the result
    plt.savefig('data/processed/pca_plot.png')
    print("✅ PCA Plot saved to data/processed/pca_plot.png")
    plt.show()

if __name__ == "__main__":
    run_eda()