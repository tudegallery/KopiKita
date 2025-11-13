import pandas as pd
import os

def analyze_products():
    data_path = "data/processed/final_report.csv"
    if not os.path.exists(data_path):
        print("File final_report.csv belum ditemukan. Jalankan etl.load dulu.")
        return

    df = pd.read_csv(data_path)
    print("=== PRODUCT ANALYSIS REPORT ===\n")

    # Total penjualan per produk
    product_sales = df.groupby("name_y")["total"].sum().sort_values(ascending=False)
    print("Top 5 Produk Berdasarkan Penjualan:")
    print(product_sales.head(5))

    # Total kuantitas per produk
    product_quantity = df.groupby("name_y")["quantity"].sum().sort_values(ascending=False)
    print("\nTop 5 Produk Berdasarkan Kuantitas Terjual:")
    print(product_quantity.head(5))

    # Analisis per kategori (jika kolom ada)
    if "category" in df.columns:
        category_sales = df.groupby("category")["total"].sum().sort_values(ascending=False)
        print("\nPenjualan Berdasarkan Kategori:")
        print(category_sales)

    # Simpan hasil ringkasan
    output_path = "data/processed/product_summary.csv"
    summary_df = pd.DataFrame({
        "top_product": [product_sales.index[0]],
        "top_quantity_product": [product_quantity.index[0]],
        "top_product_sales": [product_sales.iloc[0]],
        "top_quantity_sold": [product_quantity.iloc[0]]
    })
    summary_df.to_csv(output_path, index=False)

    print(f"\nLaporan ringkas disimpan ke: {output_path}")

if __name__ == "__main__":
    analyze_products()
