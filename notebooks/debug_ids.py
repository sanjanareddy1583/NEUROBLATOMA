import pandas as pd

# Load just the column headers for mRNA (very fast)
mrna_cols = pd.read_csv('data/processed/mrna_raw.csv', index_col=0, nrows=0).columns.tolist()

# Load the metadata table
meta = pd.read_csv('data/processed/clinical_metadata.csv')

print("--- mRNA ID Format ---")
print(mrna_cols[:5])  # Show first 5

print("\n--- Metadata ID Format ---")
print(meta['Patient_ID'].head(5).tolist())

# Check for a specific common ID
sample_id = "NB001" 
print(f"\nSearching for '{sample_id}'...")
print(f"In mRNA? {any(sample_id in str(x) for x in mrna_cols)}")
print(f"In Metadata? {any(sample_id in str(x) for x in meta['Patient_ID'])}")