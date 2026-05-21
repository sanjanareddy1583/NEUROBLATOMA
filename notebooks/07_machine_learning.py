import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import os

print("🤖 Training the AI Risk Predictor...")

# 1. Load your processed data
mrna = pd.read_csv('data/processed/mrna_final.csv', index_col=0)
metadata = pd.read_csv('data/processed/metadata_final.csv')
top_20_df = pd.read_csv('results/top_20_biomarkers.csv')
top_genes = top_20_df['Gene'].tolist()

# 2. Prepare Features (X) and Target (y)
# We only give the AI the data for your Top 20 genes
X = mrna.loc[top_genes].T  
y = metadata['high_risk']

# 3. Split the data (80% for training, 20% for testing)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Initialize and Train the Random Forest
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. Make Predictions and Calculate Accuracy
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("-" * 30)
print(f"🎯 AI MODEL ACCURACY: {accuracy * 100:.2f}%")
print("-" * 30)
print("\nDetailed Performance Report:")
print(classification_report(y_test, predictions))

# 6. Save results
os.makedirs('results', exist_ok=True)
with open('results/ai_performance.txt', 'w') as f:
    f.write(f"Accuracy: {accuracy * 100:.2f}%\n")
    f.write(classification_report(y_test, predictions))

print("\n✅ AI results saved to results/ai_performance.txt")