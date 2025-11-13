import pandas as pd
import os

def analyze_trends():
    data_path = "data/processed/final_report.csv"
    if not os.path.exists(data_path):
        print("File final_report.csv belum ditemukan. Jalankan etl.load dulu.")
        return

    df = pd.read_csv(data_path)
    print("=== TREND ANALYSIS REPORT ===\n")

    # Pastikan kolom tanggal tersedia dan valid
    if "date" not in df.columns:
        print("Kolom 'date' tidak ditemukan pada dataset.")
        return

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])
    df["month"] = df["date"].dt.to_period("M")

    # Tren total penjualan per bulan
    monthly_sales = df.groupby("month")["total"].sum()
    print("Total Penjualan per Bulan:")
    print(monthly_sales)

    # Tren jumlah transaksi per bulan
    monthly_transactions = df.groupby("month")["total"].count()
    print("\nJumlah Transaksi per Bulan:")
    print(monthly_transactions)

    # Penjualan berdasarkan channel jika ada
    channel_column = None
    for c in df.columns:
        if "channel" in c:
            channel_column = c
            break

    if channel_column:
        sales_by_channel = df.groupby(channel_column)["total"].sum()
        print(f"\nPenjualan Berdasarkan Channel ({channel_column}):")
        print(sales_by_channel)

    # Simpan hasil ke CSV
    output_path = "data/processed/trend_summary.csv"
    summary_df = pd.DataFrame({
        "latest_month": [monthly_sales.index[-1].strftime("%Y-%m")],
        "latest_month_sales": [monthly_sales.iloc[-1]],
        "most_profitable_month": [monthly_sales.idxmax().strftime("%Y-%m")],
        "most_profitable_value": [monthly_sales.max()]
    })
    summary_df.to_csv(output_path, index=False)

    print(f"\nLaporan ringkas disimpan ke: {output_path}")

if __name__ == "__main__":
    analyze_trends()
