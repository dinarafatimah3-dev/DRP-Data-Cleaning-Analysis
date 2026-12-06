DRP - Data Analysis

Deskripsi Proyek

Proyek ini merupakan bagian dari tugas Data Review Project (DRP) yang berfokus pada analisis data ulasan aplikasi Gojek. Dataset yang digunakan berasal dari Kaggle, yaitu "GojekAppReviewV4.0.0-V4.9.3_Cleaned.csv", yang telah melalui proses data cleaning pada tahap sebelumnya.

Tujuan Analisis

Analisis dilakukan untuk memperoleh informasi mengenai karakteristik ulasan pengguna, penilaian terhadap aplikasi, serta perkembangan jumlah ulasan berdasarkan waktu dan versi aplikasi.

Dataset

Dataset yang digunakan dalam analisis adalah "03_data_bersih.csv", dengan jumlah 224.923 baris data dan 5 kolom, yaitu:

- "userName": Nama pengguna.
- "content": Isi ulasan.
- "score": Rating atau penilaian pengguna.
- "at": Tanggal ulasan.
- "appVersion": Versi aplikasi Gojek.

Tahapan Analisis

1. Memuat dataset hasil data cleaning.
2. Mengidentifikasi tipe dan kategori kolom.
3. Melakukan ekstraksi data waktu menjadi tahun, bulan, dan kuartal.
4. Menghitung Key Performance Indicators (KPI).
5. Menganalisis jumlah ulasan dan rata-rata rating berdasarkan versi aplikasi.
6. Menganalisis tren ulasan bulanan.
7. Menghitung pertumbuhan jumlah ulasan tahunan.
8. Membuat peringkat versi aplikasi dan periode berdasarkan jumlah ulasan.

Key Performance Indicators (KPI)

KPI yang digunakan meliputi:

- Total ulasan.
- Rata-rata rating.
- Jumlah ulasan bintang 5.
- Persentase ulasan bintang 5.
- Jumlah pengguna unik.

Struktur File

- "analisis.py": Script Python untuk melakukan seluruh proses analisis.
- "hasil_analisis/": Folder yang berisi hasil analisis dalam format CSV.
  - "kpi.csv"
  - "analisis_per_versi.csv"
  - "tren_bulanan.csv"
  - "pertumbuhan_tahunan.csv"
  - "peringkat_versi.csv"
  - "peringkat_bulanan.csv"

Tools

- Python
- Pandas
- Visual Studio Code

Hasil

Seluruh hasil analisis disimpan dalam folder "hasil_analisis" dalam format CSV untuk memudahkan proses pemeriksaan dan pengolahan data lebih lanjut.