import pandas as pd
import os

def load_processed_data():
    base_path = "data/processed"

    sales_path = os.path.join(base_path, "sales_clean.csv")
    customers_path = os.path.join(base_path, "customers_clean.csv")
    products_path = os.path.join(base_path, "products_clean.csv")

    sales = pd.read_csv(sales_path)
    customers = pd.read_csv(customers_path)
    products = pd.read_csv(products_path)

    merged = (
        sales
        .merge(customers, on="customer_id", how="left")
        .merge(products, on="product_id", how="left")
    )

    output_path = os.path.join(base_path, "final_report.csv")
    merged.to_csv(output_path, index=False)

    print(f"\nData final berhasil digabung dan disimpan ke: {output_path}")
    print(f"Total baris: {len(merged)}")
    print(f"Kolom: {list(merged.columns)}")


if __name__ == "__main__":
    print("=== LOAD PIPELINE ===")
    load_processed_data()
