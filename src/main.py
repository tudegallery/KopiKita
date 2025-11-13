import sys
import os

sys.path.append(os.path.dirname(__file__))

from Development.Python.KopiKita.src.etl.extract.extract import load_raw_data
from Development.Python.KopiKita.src.etl.transform.transform import clean_data
from Development.Python.KopiKita.src.etl.load.load import save_to_db
from analysis.sales_analysis import analyze_sales

def main():
    print("KopiKita Data Pipeline Started")

    sales, customers, products = load_raw_data()

    clean_sales = clean_data(sales)

    save_to_db(clean_sales)

    analyze_sales(clean_sales)

    print("Pipeline Selesai!")

if __name__ == "__main__":
    main()
