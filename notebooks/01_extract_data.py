import pandas as pd
import gzip
import os

def extract_data():
    raw_dir = 'data/raw'
    proc_dir = 'data/processed'

    # 1. mRNA (Table format)
    print("Processing mRNA...")
    df_mrna = pd.read_csv(os.path.join(raw_dir, 'GSE49711_SEQC_NB_TAV_T_log2.final.txt.gz'), 
                          compression='gzip', sep='\t', index_col=0)
    df_mrna.to_csv(os.path.join(proc_dir, 'mrna_raw.csv'))
    print(f"✅ mRNA Shape: {df_mrna.shape}")

    # 2. miRNA (Table format)
    print("Processing miRNA...")
    df_mirna = pd.read_csv(os.path.join(raw_dir, 'GSE49712_gene_FPKM.txt.gz'), 
                           compression='gzip', sep='\t', index_col=0)
    df_mirna.to_csv(os.path.join(proc_dir, 'mirna_raw.csv'))
    print(f"✅ miRNA Shape: {df_mirna.shape}")

    # 3. Methylation (Series Matrix format)
    print("Processing Methylation...")
    path = os.path.join(raw_dir, 'GSE49710_series_matrix.txt.gz')
    start_line = 0
    with gzip.open(path, 'rt', encoding='utf-8', errors='ignore') as f:
        for i, line in enumerate(f):
            if '!series_matrix_table_begin' in line:
                start_line = i + 1
                break
    df_meth = pd.read_csv(path, compression='gzip', sep='\t', skiprows=start_line, index_col=0, low_memory=False)
    df_meth = df_meth[~df_meth.index.astype(str).str.contains('!series_matrix_table_end')]
    df_meth.to_csv(os.path.join(proc_dir, 'methylation_raw.csv'))
    print(f"✅ Methylation Shape: {df_meth.shape}")

if __name__ == "__main__":
    extract_data()