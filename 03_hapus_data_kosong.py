import pandas as pd

# MEMBACA DATA HASIL STANDARISASI TEKS
df = pd.read_csv("02_data_terstandarisasi.csv")

# MEMERIKSA JUMLAH DATA KOSONG SEBELUM CLEANING
print("DATA KOSONG SEBELUM CLEANING:")
print(df.isnull().sum())

# MEMERIKSA JENIS DATA KOSONG
print("Data NaN:",
df["content"].isna().sum())
print("Ulasan hanya spasi:",
df["content"].str.strip().eq("").sum())

# MENGHAPUS BARIS DENGAN ISI ULASAN KOSONG
df_bersih = df.dropna(subset=["content"]).copy()

# MENGHAPUS ISI ULASAN YANG HANYA BERUPA SPASI ATAU KOSONG
df_bersih = df_bersih[
    df_bersih["content"].str.strip().ne("")
].copy()

# MENAMPILKAN JUMLAH DATA SEBELUM DAN SESUDAH CLEANING
print("\nJUMLAH DATA SEBELUM CLEANING:", len(df))
print("JUMLAH DATA SETELAH CLEANING:", len(df_bersih))
print("JUMLAH DATA YANG DIHAPUS:", len(df) - len(df_bersih))

# MEMERIKSA KEMBALI DATA KOSONG
print("\nDATA KOSONG SETELAH CLEANING:")
print(df_bersih.isnull().sum())

# MENYIMPAN DATA HASIL AKHIR
df_bersih.to_csv("03_data_bersih.csv", index=False)

print("\nDataset akhir berhasil disimpan!")