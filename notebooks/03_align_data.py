import pandas as pd
import os

def align_datasets():
    print("🚀 Loading processed data...")
    mrna = pd.read_csv('data/processed/mrna_raw.csv', index_col=0)
    meth = pd.read_csv('data/processed/methylation_raw.csv', index_col=0, low_memory=False)
    meta = pd.read_csv('data/processed/clinical_metadata.csv')
    
    # 1. CLEAN METHYLATION (Remove GSM header junk)
    meth_cols = [c for c in meth.columns if c.startswith('GSM')]
    meth = meth[meth_cols].apply(pd.to_numeric, errors='coerce').dropna(how='all')
    print(f"✅ Methylation cleaned: {meth.shape[1]} patients.")

    # 2. STANDARDIZE METADATA IDs
    # Changes "SEQC NB patient 001" -> "SEQC_NB001"
    print("🧹 Standardizing Metadata IDs...")
    meta['Patient_ID'] = meta['Patient_ID'].str.replace(' NB patient ', '_NB')
    
    # 3. IDENTIFY mRNA PATIENT COLUMNS
    # Only keep columns that have 'NB' in them (skips 'Gene', 'Chromosome', etc.)
    mrna_patient_cols = [c for c in mrna.columns if 'NB' in str(c)]
    mrna = mrna[mrna_patient_cols]
    print(f"✅ Filtered mRNA to {len(mrna_patient_cols)} patient columns.")

    # 4. FIND MATCHES
    common_ids = list(set(mrna.columns) & set(meta['Patient_ID']))
    print(f"🤝 Match found! {len(common_ids)} patients are in both files.")

    if len(common_ids) == 0:
        print("❌ Still 0 matches. Let's look at one of each:")
        print(f"Sample mRNA ID: {mrna.columns[0]}")
        print(f"Sample Meta ID: {meta['Patient_ID'].iloc[0]}")
        return

    # 5. SUBSET & SORT (Aligning the order)
    meta_final = meta[meta['Patient_ID'].isin(common_ids)].sort_values('Patient_ID')
    mrna_final = mrna[meta_final['Patient_ID']]
    
    # Match Methylation using the GSM_ID
    meth_ids = meta_final['GSM_ID'].tolist()
    meth_final = meth[meth_ids]

    # 6. SAVE
    mrna_final.to_csv('data/processed/mrna_final.csv')
    meth_final.to_csv('data/processed/methylation_final.csv')
    meta_final.to_csv('data/processed/metadata_final.csv', index=False)
    
    print("\n🎉 ALL DATA ALIGNED AND SAVED!")
    print(f"Final Study Size: {len(common_ids)} patients.")

if __name__ == "__main__":
    align_datasets()