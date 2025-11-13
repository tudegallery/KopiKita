# ☕ KopiKita Data Pipeline

Proyek ini merupakan mini data pipeline untuk menganalisis penjualan kopi menggunakan **Python**.  
Pipeline mencakup proses **ETL (Extract - Transform - Load)**, **analisis data**, dan **visualisasi interaktif** menggunakan Streamlit.

---

## 🚀 Fitur Utama

- **ETL Otomatis**
  - Ekstraksi data mentah dari `data/raw/`
  - Transformasi dan pembersihan data
  - Penggabungan antar tabel (sales, customers, products)
  - Output hasil ke `data/processed/final_report.csv`

- **Analisis Penjualan**
  - Analisis pelanggan (`customer_analysis.py`)
  - Analisis produk (`product_analysis.py`)
  - Analisis tren penjualan (`trend_analysis.py`)
  - Analisis penjualan total (`sales_analysis.py`)

- **Visualisasi Dashboard**
  - Menampilkan insight dari data menggunakan **Streamlit** & **Plotly**