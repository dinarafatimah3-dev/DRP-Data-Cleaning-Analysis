import pandas as pd

# 1. MEMBACA DATASET
df = pd.read_csv("03_data_bersih.csv")

# 2. MENGUBAH KOLOM WAKTU
df["at"] = pd.to_datetime(df["at"], errors="coerce")

# 3. MEMBUAT KOLOM TURUNAN
df["tahun"] = df["at"].dt.year
df["bulan"] = df["at"].dt.month
df["kuartal"] = df["at"].dt.quarter

# 4. MEMERIKSA DATA
print("UKURAN DATASET:")
print(df.shape)

print("\nINFORMASI DATASET:")
df.info()

print("\nLIMA DATA PERTAMA:")
print(df.head())

print("\nRENTANG WAKTU:")
print("Tanggal paling awal:", df["at"].min())
print("Tanggal paling akhir:", df["at"].max())

# ==================================
# PERHITUNGAN KPI
# ==================================

import os

# Membuat folder untuk menyimpan hasil analisis
os.makedirs("hasil_analisis", exist_ok=True)

# Menghitung KPI
total_ulasan = len(df)
rata_rata_rating = df["score"].mean()
ulasan_bintang_5 = (df["score"] == 5).sum()
persentase_bintang_5 = (df["score"] == 5).mean() * 100
jumlah_pengguna = df["userName"].nunique()

# Membuat tabel KPI
kpi = pd.DataFrame({
    "KPI": [
        "Total Ulasan",
        "Rata-rata Rating",
        "Ulasan Bintang 5",
        "Persentase Bintang 5",
        "Jumlah Pengguna Unik"
    ],
    "Nilai": [
        total_ulasan,
        rata_rata_rating,
        ulasan_bintang_5,
        persentase_bintang_5,
        jumlah_pengguna
    ]
})

print("\nHASIL KPI:")
print(kpi)

# Menyimpan hasil KPI
kpi.to_csv("hasil_analisis/kpi.csv", index=False)

# ==================================
# ANALISIS BERDASARKAN VERSI APLIKASI
# ==================================

analisis_versi = df.groupby("appVersion").agg(
    jumlah_ulasan=("score", "count"),
    rata_rata_rating=("score", "mean")
).reset_index()

# Mengurutkan berdasarkan jumlah ulasan terbanyak
analisis_versi = analisis_versi.sort_values(
    by="jumlah_ulasan",
    ascending=False
)

print("\nANALISIS BERDASARKAN VERSI APLIKASI:")
print(analisis_versi)

# Menyimpan hasil analisis
analisis_versi.to_csv(
    "hasil_analisis/analisis_per_versi.csv",
    index=False
)

# ==================================
# ANALISIS TREN BULANAN
# ==================================

tren_bulanan = df.groupby(
    ["tahun", "bulan"]
).agg(
    jumlah_ulasan=("score", "count"),
    rata_rata_rating=("score", "mean")
).reset_index()

# Mengurutkan berdasarkan tahun dan bulan
tren_bulanan = tren_bulanan.sort_values(
    by=["tahun", "bulan"]
)

print("\nTREN ULASAN BULANAN:")
print(tren_bulanan)

# Menyimpan hasil analisis
tren_bulanan.to_csv(
    "hasil_analisis/tren_bulanan.csv",
    index=False
)

# ==================================
# ANALISIS PERTUMBUHAN TAHUNAN
# ==================================

pertumbuhan_tahunan = df.groupby("tahun").agg(
    jumlah_ulasan=("score", "count"),
    rata_rata_rating=("score", "mean")
).reset_index()

# Menghitung persentase pertumbuhan jumlah ulasan
pertumbuhan_tahunan["pertumbuhan (%)"] = (
    pertumbuhan_tahunan["jumlah_ulasan"].pct_change() * 100
)

print("\nPERTUMBUHAN ULASAN TAHUNAN:")
print(pertumbuhan_tahunan)

# Menyimpan hasil analisis
pertumbuhan_tahunan.to_csv(
    "hasil_analisis/pertumbuhan_tahunan.csv",
    index=False
)

# ==================================
# ANALISIS PERINGKAT
# ==================================

# 1. PERINGKAT VERSI APLIKASI

peringkat_versi = df.groupby("appVersion").agg(
    jumlah_ulasan=("score", "count"),
    rata_rata_rating=("score", "mean")
).reset_index()

peringkat_versi["persentase_ulasan"] = (
    peringkat_versi["jumlah_ulasan"] / len(df) * 100
)

peringkat_versi = peringkat_versi.sort_values(
    by="jumlah_ulasan",
    ascending=False
)

peringkat_versi["peringkat"] = range(
    1, len(peringkat_versi) + 1
)

print("\nPERINGKAT VERSI APLIKASI:")
print(peringkat_versi)

peringkat_versi.to_csv(
    "hasil_analisis/peringkat_versi.csv",
    index=False
)


# 2. PERINGKAT BULAN

peringkat_bulanan = tren_bulanan.sort_values(
    by="jumlah_ulasan",
    ascending=False
).copy()

peringkat_bulanan["peringkat"] = range(
    1, len(peringkat_bulanan) + 1
)

print("\nPERINGKAT BULAN DENGAN ULASAN TERBANYAK:")
print(peringkat_bulanan.head(10))

peringkat_bulanan.to_csv(
    "hasil_analisis/peringkat_bulanan.csv",
    index=False
)


# 3. MENAMPILKAN PERIODE DENGAN ULASAN TERBANYAK

bulan_tertinggi = peringkat_bulanan.iloc[0]

print("\nPERIODE DENGAN ULASAN TERBANYAK:")
print("Tahun:", bulan_tertinggi["tahun"])
print("Bulan:", bulan_tertinggi["bulan"])
print("Jumlah ulasan:", bulan_tertinggi["jumlah_ulasan"])