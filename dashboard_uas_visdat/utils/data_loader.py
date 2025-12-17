import pandas as pd
import os

# --- KONFIGURASI PATH ---
# Sesuaikan nama file persis dengan yang Anda miliki di folder 'data'
DATA_DIR = "data"

def clean_currency_string(x):
    """Membersihkan string angka format '1.000,00' atau '1,000.00' menjadi float"""
    if isinstance(x, str):
        # Hapus titik dan koma, asumsi data ribuan tanpa desimal aneh
        clean = x.replace(',', '').replace('.', '').replace('-', '0').strip()
        return float(clean) if clean else 0.0
    return x

def load_oil_price():
    """Memuat data harga minyak global (Brent)"""
    path = os.path.join(DATA_DIR, "POILBREUSDM.csv")
    df = pd.read_csv(path)
    df['DATE'] = pd.to_datetime(df['observation_date'])
    df['Tahun'] = df['DATE'].dt.year
    # Agregasi rata-rata per tahun
    df_yearly = df.groupby('Tahun')['POILBREUSDM'].mean().reset_index()
    # Filter data mulai 2010 agar relevan
    return df_yearly[df_yearly['Tahun'] >= 2010]

def load_subsidy_gap():
    """Memuat data disparitas harga subsidi vs non-subsidi"""
    # 1. Ubah ekstensi file dari .csv menjadi .xlsx
    path = os.path.join(DATA_DIR, "dataset_subsisi_bbm.xlsx") 
    
    # 2. Gunakan read_excel untuk file .xlsx
    # Pastikan kamu sudah install openpyxl (pip install openpyxl)
    return pd.read_excel(path)

def load_sales_volume():
    """Menggabungkan data konsumsi Gasoline dan Solar"""
    path_gas = os.path.join(DATA_DIR, "konsumsi-bbm-gasoline.xlsx - fokus pada data bbm saja, karen.csv")
    path_solar = os.path.join(DATA_DIR, "konsumsi-solar.xlsx - fokus pada data bbm saja, karen.csv")
    
    df_gas = pd.read_csv(path_gas)
    df_solar = pd.read_csv(path_solar)
    
    # Cleaning kolom angka
    for col in df_gas.columns[1:]:
        df_gas[col] = df_gas[col].apply(clean_currency_string)
    for col in df_solar.columns[1:]:
        df_solar[col] = df_solar[col].apply(clean_currency_string)
        
    # Merge
    df_merged = pd.merge(df_gas, df_solar, on='Tahun', how='outer')
    
    # Konversi ke Juta KL
    cols = [c for c in df_merged.columns if c != 'Tahun']
    for c in cols:
        df_merged[c] = df_merged[c] / 1_000_000
        
    return df_merged

def load_regional_prices():
    """Memuat data harga per provinsi"""
    path = os.path.join(DATA_DIR, "dataset_harga_perdesember2025.xlsx - Sheet1.csv")
    df = pd.read_csv(path)
    df = df.rename(columns={'Unnamed: 0': 'Provinsi'})
    
    # Pastikan kolom harga numerik
    numeric_cols = ['pertamax', 'pertamina biosolar', 'pertalite']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            
    return df

def load_competitors():
    """Memuat perbandingan harga BUMN vs Swasta"""
    path = os.path.join(DATA_DIR, "harga-bbm-pertamina,-shell,-vivo,-dan-bp-berdasarkan-jenis-(maret-2025).xlsx - Data.csv")
    df = pd.read_csv(path)
    
    # Transpose untuk visualisasi bar chart yang mudah
    df_melt = df.melt(id_vars=['Nama Data'], var_name='Jenis BBM', value_name='Harga (Ribu)')
    # Filter hanya RON 92 dan Diesel CN 53 (Apple-to-apple comparison)
    df_melt = df_melt[df_melt['Jenis BBM'].isin(['ron 92', 'cn53'])]
    # Konversi ke Rupiah penuh (asumsi data asli dalam ribuan misal 12.9)
    df_melt['Harga Rupiah'] = df_melt['Harga (Ribu)'] * 1000
    
    return df_melt