import pandas as pd
from sklearn.feature_selection import mutual_info_classif
import os

# 1. Load the aligned data
print("📂 Loading aligned 498-patient cohort...")
mrna = pd.read_csv('data/processed/mrna_final.csv', index_col=0)
metadata = pd.read_csv('data/processed/metadata_final.csv')

# 2. Prepare Data for Scikit-learn
# Scikit-learn expects: X = Features (Genes), y = Target (Risk Label)
X = mrna.T  # Transpose so patients are rows, genes are columns
y = metadata['high_risk'] # 1 for High Risk, 0 for Low Risk

print(f"🔬 Analyzing {X.shape[1]} genes for 498 patients...")

# 3. Feature Selection using Mutual Information
# This calculates how much each gene "tells us" about the Risk Label
importances = mutual_info_classif(X, y, random_state=42)

# 4. Create a Ranking Table
feature_info = pd.DataFrame({
    'Gene': X.columns,
    'Importance_Score': importances
}).sort_values(by='Importance_Score', ascending=False)

# 5. Save the Top 20 Biomarkers
top_20 = feature_info.head(20)
print("\n🏆 TOP 20 BIOMARKERS FOUND:")
print(top_20)

os.makedirs('results', exist_ok=True)
top_20.to_csv('results/top_20_biomarkers.csv', index=False)
print("\n✅ Top 20 Biomarkers saved to results/top_20_biomarkers.csv")