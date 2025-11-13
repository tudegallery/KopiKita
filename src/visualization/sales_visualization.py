import pandas as pd
import matplotlib.pyplot as plt
import os

def load_data():
    data_path = "data/processed/final_report.csv"
    if not os.path.exists(data_path):
        print("❌ File final_report.csv tidak ditemukan. Jalankan pipeline ETL terlebih dahulu.")
        return None
    return pd.read_csv(data_path)

def visualize_sales_by_city(df):
    city_sales = df.groupby("city")["total"].sum().sort_values(ascending=False)
    plt.figure(figsize=(8,5))
    city_sales.plot(kind="bar", color="skyblue", edgecolor="black")
    plt.title("Sales by City")
    plt.ylabel("Total Sales (Rp)")
    plt.xlabel("City")
    plt.tight_layout()
    save_chart("sales_by_city.png")
    plt.close()

def visualize_sales_by_channel(df):
    channel_sales = df.groupby("channel_x")["total"].sum()
    plt.figure(figsize=(6,6))
    channel_sales.plot(kind="pie", autopct="%1.1f%%", startangle=90)
    plt.title("Sales Distribution by Channel")
    plt.ylabel("")
    plt.tight_layout()
    save_chart("sales_by_channel.png")
    plt.close()

def visualize_top_products(df):
    product_sales = (
        df.groupby("name_y")["quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )
    plt.figure(figsize=(8,5))
    product_sales.plot(kind="barh", color="orange", edgecolor="black")
    plt.title("Top 5 Best-Selling Products")
    plt.xlabel("Quantity Sold")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    save_chart("top_products.png")
    plt.close()

def save_chart(filename):
    reports_path = "reports/charts"
    os.makedirs(reports_path, exist_ok=True)
    output_path = os.path.join(reports_path, filename)
    plt.savefig(output_path, dpi=300)
    print(f"    Grafik disimpan: {output_path}")

def main():
    print("=== SALES VISUALIZATION PIPELINE ===\n")
    df = load_data()
    if df is None:
        return

    visualize_sales_by_city(df)
    visualize_sales_by_channel(df)
    visualize_top_products(df)

    print("\nSemua grafik berhasil dibuat di folder 'reports/charts/'")

if __name__ == "__main__":
    main()
