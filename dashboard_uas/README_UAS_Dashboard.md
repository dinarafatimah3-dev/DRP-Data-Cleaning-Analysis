# Dashboard Analisis Ulasan Aplikasi Gojek

## Deskripsi
Proyek UAS Data Raya dan Pemrograman berupa dashboard interaktif untuk menganalisis ulasan pengguna aplikasi Gojek menggunakan Python dan Streamlit.

## Dataset
Dataset yang digunakan adalah data ulasan aplikasi Gojek yang telah melalui proses cleaning.

File dataset: `03_data_bersih.csv`

## Fitur Dashboard
- Ringkasan statistik (KPI).
- Filter rentang tanggal.
- Filter rating pengguna.
- Filter versi aplikasi.
- Grafik distribusi rating.
- Grafik tren jumlah ulasan per bulan.
- Grafik rata-rata rating berdasarkan versi aplikasi.
- Tabel dataset dan unduhan data hasil filter.

## Teknologi
- Python
- Pandas
- Streamlit
- Plotly

## Cara Menjalankan
1. Instal library:
   `pip install -r requirements.txt`
2. Jalankan dashboard:
   `streamlit run app.py`