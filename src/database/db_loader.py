import pandas as pd
from src.database.db_connection import get_connection

def load_to_db(csv_path="data/processed/final_report.csv"):
    conn = get_connection()
    df = pd.read_csv(csv_path)
    df.to_sql("sales", conn, if_exists="replace", index=False)
    conn.close()
    print("Data berhasil dimasukkan ke database.")
