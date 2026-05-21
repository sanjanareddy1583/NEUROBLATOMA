import pandas as pd
import gzip
import os

def extract_clinical_data():
    raw_path = 'data/raw/GSE49710_series_matrix.txt.gz'
    out_path = 'data/processed/clinical_metadata.csv'
    
    metadata = {}
    
    print("Reading clinical labels and patient titles...")
    with gzip.open(raw_path, 'rt', encoding='utf-8', errors='ignore') as f:
        for line in f:
            # 1. Get the SEQC IDs (SEQC_NB001, etc.)
            if line.startswith('!Sample_title'):
                metadata['Patient_ID'] = [v.strip().replace('"', '') for v in line.strip().split('\t')[1:]]
            
            # 2. Get the GSM IDs (GSM12345, etc.)
            if line.startswith('!Sample_geo_accession'):
                metadata['GSM_ID'] = [v.strip().replace('"', '') for v in line.strip().split('\t')[1:]]
            
            # 3. Get the Clinical Characteristics
            if line.startswith('!Sample_characteristics_ch1'):
                parts = line.strip().split('\t')[1:]
                # Clean the label (remove " and :)
                label = parts[0].split(':')[0].strip().replace('"', '').replace(' ', '_')
                # Clean the values
                values = [p.split(':')[-1].strip().replace('"', '') for p in parts]
                metadata[label] = values
            
            if '!series_matrix_table_begin' in line:
                break

    df = pd.DataFrame(metadata)
    df.to_csv(out_path, index=False)
    print(f"✅ Success! Metadata cleaned for {len(df)} patients.")
    print(f"Clean columns: {df.columns.tolist()}")

if __name__ == "__main__":
    extract_clinical_data()