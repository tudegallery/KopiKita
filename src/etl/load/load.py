import pandas as pd
import os

def load_data():
    print("=== LOADING DATA ===")

    processed_path = "data/processed/final_report.csv"
    if not os.path.exists(processed_path):
        print("File final_report.csv belum ditemukan. Jalankan transform.py terlebih dahulu.")
        return

    df = pd.read_csv(processed_path)

    print(f"Total baris data: {len(df)}")
    print(f"Kolom tersedia: {list(df.columns)}")

    # Validasi sederhana
    if df.isnull().sum().any():
        print("\nPeringatan: Ada nilai kosong dalam data, pertimbangkan untuk membersihkannya.")

    # Preview beberapa baris
    print("\nContoh 5 data teratas:")
    print(df.head())

    print("\nData siap digunakan untuk analisis atau dimasukkan ke database.")

if __name__ == "__main__":
    load_data()

