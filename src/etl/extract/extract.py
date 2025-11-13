import pandas as pd
import os

RAW_PATH = "data/raw"

def load_csv(filename):
    """Membaca file CSV dan mengembalikan DataFrame."""
    path = os.path.join(RAW_PATH, filename)
    if not os.path.exists(path):
        raise FileNotFoundError(f"File tidak ditemukan: {path}")
    df = pd.read_csv(path)
    print(f"{filename} berhasil dibaca ({len(df)} baris)")
    return df

def check_data_health(df, name):
    """Cek apakah ada missing values, duplikat, dan tampilkan info umum."""
    print(f"\nMengecek data: {name}")
    print("-" * 40)
    print(f"Baris: {len(df)}, Kolom: {len(df.columns)}")
    print(f"Kolom: {list(df.columns)}")
    print(f"Missing values:\n{df.isnull().sum()}")
    print(f"Jumlah duplikat: {df.duplicated().sum()}")
    print("-" * 40)

def main():
    try:
        sales = load_csv("sales.csv")
        customers = load_csv("customers.csv")
        products = load_csv("products.csv")

        check_data_health(sales, "Sales Data")
        check_data_health(customers, "Customer Data")
        check_data_health(products, "Product Data")

        print("\nSemua data berhasil diekstrak & dicek.")
    except Exception as e:
        print(f"Terjadi error: {e}")

if __name__ == "__main__":
    main()
