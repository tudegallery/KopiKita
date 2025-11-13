import pandas as pd

def analyze_customers(path="data/processed/final_report.csv"):
    df = pd.read_csv(path)
    summary = (
        df.groupby("name_x")[["total", "quantity"]]
        .sum()
        .sort_values(by="total", ascending=False)
    )
    summary.to_csv("data/processed/customer_summary.csv")
    print("Customer analysis complete.")

if __name__ == "__main__":
    analyze_customers()
