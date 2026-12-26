import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Dashboard Ulasan Gojek",
    page_icon="🚖",
    layout="wide"
)

st.title("🚖 Dashboard Analisis Ulasan Aplikasi Gojek")
st.markdown(
    "Dashboard interaktif untuk menganalisis rating, "
    "jumlah ulasan, dan versi aplikasi Gojek."
)

# ==========================================
# 2. MEMBACA DATA
# ==========================================

@st.cache_data
def load_data():
    df = pd.read_csv("03_data_bersih.csv")

    df["at"] = pd.to_datetime(df["at"], errors="coerce")
    df["score"] = pd.to_numeric(df["score"], errors="coerce")

    df = df.dropna(subset=["content", "score"]).copy()
    df["appVersion"] = df["appVersion"].fillna("Tidak diketahui")

    df["bulan"] = df["at"].dt.to_period("M").astype(str)

    return df

df = load_data()

# ==========================================
# 3. FILTER INTERAKTIF
# ==========================================

st.sidebar.header("🔎 Filter Data")

min_date = df["at"].min()
max_date = df["at"].max()

if pd.notna(min_date) and pd.notna(max_date):
    tanggal = st.sidebar.date_input(
        "Rentang tanggal ulasan",
        value=(min_date.date(), max_date.date()),
        min_value=min_date.date(),
        max_value=max_date.date()
    )

    if isinstance(tanggal, (tuple, list)) and len(tanggal) == 2:
        df = df[
            (df["at"].dt.date >= tanggal[0]) &
            (df["at"].dt.date <= tanggal[1])
        ]

daftar_rating = sorted(df["score"].dropna().unique())

rating_pilihan = st.sidebar.multiselect(
    "Pilih rating",
    options=daftar_rating,
    default=daftar_rating
)

df = df[df["score"].isin(rating_pilihan)]

daftar_versi = sorted(df["appVersion"].unique())

versi_pilihan = st.sidebar.multiselect(
    "Pilih versi aplikasi",
    options=daftar_versi,
    default=daftar_versi
)

df = df[df["appVersion"].isin(versi_pilihan)]

# ==========================================
# 4. KPI
# ==========================================

st.subheader("📊 Ringkasan Statistik")

total_ulasan = len(df)
rata_rating = df["score"].mean() if total_ulasan else 0
rating_positif = (
    (df["score"] >= 4).sum() / total_ulasan * 100
    if total_ulasan else 0
)
jumlah_versi = df["appVersion"].nunique()

kolom1, kolom2, kolom3, kolom4 = st.columns(4)

kolom1.metric("Total Ulasan", f"{total_ulasan:,}")
kolom2.metric("Rata-rata Rating", f"{rata_rating:.2f} / 5")
kolom3.metric("Rating Positif", f"{rating_positif:.1f}%")
kolom4.metric("Jumlah Versi", jumlah_versi)

st.divider()

# ==========================================
# 5. VISUALISASI
# ==========================================

if df.empty:
    st.warning("Tidak ada data untuk filter yang dipilih.")
else:
    # Grafik 1: Distribusi rating
    st.subheader("1. Bagaimana Distribusi Rating Pengguna?")

    distribusi = (
        df["score"]
        .value_counts()
        .sort_index()
        .reset_index()
    )
    distribusi.columns = ["Rating", "Jumlah Ulasan"]

    fig1 = px.bar(
        distribusi,
        x="Rating",
        y="Jumlah Ulasan",
        text="Jumlah Ulasan",
        title="Distribusi Rating Pengguna",
        color="Rating",
        color_continuous_scale="Blues"
    )
    st.plotly_chart(fig1, use_container_width=True)

    # Grafik 2: Perkembangan jumlah ulasan
    st.subheader("2. Bagaimana Perkembangan Jumlah Ulasan?")

    data_waktu = df.dropna(subset=["at"]).copy()
    data_waktu["Bulan"] = data_waktu["at"].dt.to_period("M").astype(str)

    tren = (
        data_waktu.groupby("Bulan")
        .size()
        .reset_index(name="Jumlah Ulasan")
    )

    fig2 = px.line(
        tren,
        x="Bulan",
        y="Jumlah Ulasan",
        markers=True,
        title="Tren Jumlah Ulasan per Bulan"
    )
    st.plotly_chart(fig2, use_container_width=True)

    # Grafik 3: Rating berdasarkan versi aplikasi
    st.subheader("3. Versi Aplikasi Mana yang Memiliki Rating Tertinggi?")

    rating_versi = (
        df.groupby("appVersion")
        .agg(
            Rata_Rata_Rating=("score", "mean"),
            Jumlah_Ulasan=("score", "count")
        )
        .reset_index()
        .sort_values("Rata_Rata_Rating", ascending=False)
    )

    fig3 = px.bar(
        rating_versi,
        x="appVersion",
        y="Rata_Rata_Rating",
        hover_data=["Jumlah_Ulasan"],
        title="Rata-rata Rating Berdasarkan Versi Aplikasi",
        labels={
            "appVersion": "Versi Aplikasi",
            "Rata_Rata_Rating": "Rata-rata Rating"
        },
        color="Rata_Rata_Rating",
        color_continuous_scale="Blues"
    )
    st.plotly_chart(fig3, use_container_width=True)

    # ==========================================
    # 6. TABEL DATA
    # ==========================================

    st.divider()
    st.subheader("📋 Dataset Ulasan Gojek")

    st.write(f"Jumlah data setelah filter: {len(df):,} baris")

    st.dataframe(
        df[["userName", "content", "score", "at", "appVersion"]],
        use_container_width=True,
        hide_index=True
    )

    # ==========================================
    # 7. UNDUH DATA
    # ==========================================

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Unduh Data Hasil Filter",
        data=csv,
        file_name="data_ulasan_gojek_filter.csv",
        mime="text/csv"
    )

st.caption("Proyek UAS Data Raya dan Pemrograman")