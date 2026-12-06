import pandas as pd

# MEMBACA DATASET MENTAH
df = pd.read_csv("GojekAppReviewV4.0.0-V4.9.3_Cleaned.csv")

# MENAMPILKAN JUMLAH DATA AWAL
print("Jumlah data awal:", len(df))

# MEMERIKSA JUMLAH DATA DUPLIKAT
jumlah_duplikat = df.duplicated().sum()
print("Jumlah data duplikat:", jumlah_duplikat)

# MENGHAPUS DATA DUPLIKAT
df_bersih = df.drop_duplicates().copy()

# MENAMPILKAN JUMLAH DATA SETELAH CLEANING
print("Jumlah data setelah cleaning:", len(df_bersih))

# MENYIMPAN HASIL CLEANING
df_bersih.to_csv("01_data_tanpa_duplikat.csv", index=False)

print("Data tanpa duplikat berhasil disimpan!")