import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="KopiKita Dashboard", layout="wide")

st.title("KopiKita Sales Dashboard")

# Load data
data_path = "data/processed/final_report.csv"
df = pd.read_csv(data_path)

# Summary metrics
total_sales = df["total"].sum()
total_customers = df["customer_id"].nunique()
total_products = df["product_id"].nunique()

st.markdown(f"### Total Sales: Rp{total_sales:,.0f}")
st.markdown(f"Customers: {total_customers} | 📦 Products: {total_products}")

top_customers = (
    df.groupby("name_x")["total"].sum().sort_values(ascending=False).head(5)
).reset_index()

fig_cust = px.bar(
    top_customers, x="name_x", y="total",
    title="Top 5 Customers", color="total", text_auto=True
)
st.plotly_chart(fig_cust, use_container_width=True)

top_products = (
    df.groupby("name_y")["quantity"].sum().sort_values(ascending=False).head(5)
).reset_index()

fig_prod = px.bar(
    top_products, x="name_y", y="quantity",
    title="Top 5 Products", color="quantity", text_auto=True
)
st.plotly_chart(fig_prod, use_container_width=True)

# Sales by City
sales_city = df.groupby("city")["total"].sum().reset_index()
fig_city = px.bar(
    sales_city, x="city", y="total",
    title="Sales by City", color="total", text_auto=True
)
st.plotly_chart(fig_city, use_container_width=True)

sales_channel = (
    df.groupby("channel_x")["total"].sum().reset_index()
)
fig_channel = px.pie(
    sales_channel, names="channel_x", values="total",
    title="Sales by Channel", hole=0.4
)
st.plotly_chart(fig_channel, use_container_width=True)
