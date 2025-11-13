import pandas as pd
import os

def analyze_sales():
    data_path = "data/processed/final_report.csv"
    
    if not os.path.exists(data_path):
        print(f"File {data_path} tidak ditemukan. Pastikan proses transform sudah dijalankan.")
        return

    df = pd.read_csv(data_path)

    print("=== SALES ANALYSIS REPORT ===\n")

    total_sales = df["total"].sum()
    print(f"Total Sales: Rp{total_sales:,.0f}")

    if "name_x" in df.columns:
        top_customers = (
            df.groupby("name_x")["total"]
            .sum()
            .sort_values(ascending=False)
            .head(3)
        )
        print("\nTop 3 Customers:")
        print(top_customers)
    else:
        print("\nKolom 'name_x' (customer) tidak ditemukan.")

    if "name_y" in df.columns:
        top_products = (
            df.groupby("name_y")["quantity"]
            .sum()
            .sort_values(ascending=False)
            .head(3)
        )
        print("\nTop 3 Products:")
        print(top_products)
    else:
        print("\nKolom 'name_y' (product) tidak ditemukan.")

    if "channel" in df.columns:
        sales_by_channel = df.groupby("channel")["total"].sum()
    elif "channel_x" in df.columns:
        sales_by_channel = df.groupby("channel_x")["total"].sum()
    elif "channel_y" in df.columns:
        sales_by_channel = df.groupby("channel_y")["total"].sum()
    else:
        sales_by_channel = None

    if sales_by_channel is not None:
        print("\nSales by Channel:")
        print(sales_by_channel)
    else:
        print("\nTidak ada kolom channel ditemukan.")

    if "city" in df.columns:
        sales_by_city = df.groupby("city")["total"].sum()
        print("\nSales by City:")
        print(sales_by_city)
    else:
        print("\nKolom 'city' tidak ditemukan.")

    output_path = "data/processed/sales_summary.csv"
    summary_df = pd.DataFrame({
        "total_sales": [total_sales],
        "top_customer": [top_customers.index[0] if 'top_customers' in locals() else None],
        "top_product": [top_products.index[0] if 'top_products' in locals() else None]
    })
    summary_df.to_csv(output_path, index=False)

    print(f"\nLaporan ringkas disimpan ke: {output_path}")


if __name__ == "__main__":
    analyze_sales()
