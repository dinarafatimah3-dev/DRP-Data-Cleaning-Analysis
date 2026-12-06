import pandas as pd

# MEMBACA DATA HASIL PENGHAPUSAN DUPLIKAT
df = pd.read_csv("01_data_tanpa_duplikat.csv")

# MENAMPILKAN CONTOH DATA SEBELUM STANDARISASI
print("DATA SEBELUM STANDARISASI:")
print(df[["userName", "content", "appVersion"]].head())

# MENGHAPUS SPASI BERLEBIH PADA NAMA PENGGUNA
df["userName"] = df["userName"].str.strip()

# MENYERAGAMKAN FORMAT HURUF NAMA PENGGUNA
df["userName"] = df["userName"].str.title()

# MENGHAPUS SPASI BERLEBIH PADA ISI ULASAN
df["content"] = df["content"].str.strip()

# MENGHAPUS SPASI BERLEBIH PADA VERSI APLIKASI
df["appVersion"] = df["appVersion"].str.strip()

# MENAMPILKAN CONTOH DATA SETELAH STANDARISASI
print("\nDATA SETELAH STANDARISASI:")
print(df[["userName", "content", "appVersion"]].head())

# MENYIMPAN HASIL STANDARISASI KE FILE CSV BARU
df.to_csv("02_data_terstandarisasi.csv", index=False)

print("\nData terstandarisasi berhasil disimpan!")