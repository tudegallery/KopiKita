import pandas as pd
import os

def transform_data():
    print("=== TRANSFORMING DATA ===")

    raw_path = "data/raw"
    processed_path = "data/processed"
    os.makedirs(processed_path, exist_ok=True)

    # Baca data mentah
    sales_path = os.path.join(raw_path, "sales.csv")
    customers_path = os.path.join(raw_path, "customers.csv")
    products_path = os.path.join(raw_path, "products.csv")

    if not (os.path.exists(sales_path) and os.path.exists(customers_path) and os.path.exists(products_path)):
        print("Pastikan ketiga file (sales.csv, customers.csv, products.csv) ada di folder data/raw.")
        return

    sales = pd.read_csv(sales_path)
    customers = pd.read_csv(customers_path)
    products = pd.read_csv(products_path)

    # Gabungkan data
    df = (
        sales
        .merge(customers, on="customer_id", how="left")
        .merge(products, on="product_id", how="left")
    )

    # Normalisasi kolom
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

    # Hitung total sales
    if "price" in df.columns and "quantity" in df.columns:
        df["total"] = df["price"] * df["quantity"]

    # Simpan hasil transformasi
    output_path = os.path.join(processed_path, "final_report.csv")
    df.to_csv(output_path, index=False)

    print(f"Data berhasil digabung dan disimpan ke: {output_path}")

if __name__ == "__main__":
    transform_data()
