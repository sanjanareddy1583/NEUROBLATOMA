import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix
import os

print("📊 Generating Visual Scoreboard (Risk Matrix)...")

# 1. Load Data
mrna = pd.read_csv('data/processed/mrna_final.csv', index_col=0)
metadata = pd.read_csv('data/processed/metadata_final.csv')
top_20_df = pd.read_csv('results/top_20_biomarkers.csv')
top_genes = top_20_df['Gene'].tolist()

X = mrna.loc[top_genes].T
y = metadata['high_risk']

# 2. Re-run the split and model (matching the previous script)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)

# 3. Create the Confusion Matrix
cm = confusion_matrix(y_test, predictions)

# 4. Plotting
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=['Low Risk', 'High Risk'], 
            yticklabels=['Low Risk', 'High Risk'])

plt.xlabel('AI Predicted Label')
plt.ylabel('Actual Patient Label')
plt.title('Neuroblastoma Risk Prediction Scoreboard (90% Accuracy)')

# 5. Save the image
os.makedirs('results', exist_ok=True)
plt.savefig('results/risk_matrix.png')
print("✅ Chart saved to: results/risk_matrix.png")
plt.show()