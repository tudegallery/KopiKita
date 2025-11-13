import pandas as pd
import os
from datetime import datetime

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"

def clean_sales_data(df):
    df.columns = df.columns.str.strip()
    
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    if "total" in df.columns:
        df["total"] = df["quantity"] * df["price"]

    df.dropna(subset=["customer_id", "product_id", "date"], inplace=True)

    df.drop_duplicates(inplace=True)

    return df

def clean_customers_data(df):
    df.columns = df.columns.str.strip()
    df["join_date"] = pd.to_datetime(df["join_date"], errors="coerce")
    df.drop_duplicates(inplace=True)
    return df

def clean_products_data(df):
    df.columns = df.columns.str.strip()
    df.drop_duplicates(inplace=True)
    return df

def save_clean_data(df, name):
    """Simpan hasil cleaning ke folder processed"""
    os.makedirs(PROCESSED_PATH, exist_ok=True)
    path = os.path.join(PROCESSED_PATH, f"{name}_clean.csv")
    df.to_csv(path, index=False)
    print(f"{name} berhasil disimpan ke {path}")

def main():
    print("\n=== CLEANING PIPELINE ===")

    sales = pd.read_csv(os.path.join(RAW_PATH, "sales.csv"))
    customers = pd.read_csv(os.path.join(RAW_PATH, "customers.csv"))
    products = pd.read_csv(os.path.join(RAW_PATH, "products.csv"))

    sales_clean = clean_sales_data(sales)
    customers_clean = clean_customers_data(customers)
    products_clean = clean_products_data(products)

    save_clean_data(sales_clean, "sales")
    save_clean_data(customers_clean, "customers")
    save_clean_data(products_clean, "products")

    print("\nSemua data berhasil dibersihkan dan disimpan.")

if __name__ == "__main__":
    main()
