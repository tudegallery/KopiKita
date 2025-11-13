import streamlit as st
import pandas as pd
import plotly.express as px
from src.database.db_connection import get_connection

st.set_page_config(page_title="KopiKita Dashboard", layout="wide")

st.title("KopiKita Dashboard v2.0")

@st.cache_data
def load_data():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM sales", conn)
    conn.close()
    return df

df = load_data()

st.metric("Total Sales", f"Rp{df['total'].sum():,.0f}")
st.metric("Total Transactions", f"{len(df):,}")

col1, col2 = st.columns(2)
with col1:
    fig1 = px.bar(df.groupby("product")["total"].sum().sort_values(ascending=False).reset_index(),
                    x="product", y="total", title="Top Products by Sales")
    st.plotly_chart(fig1, use_container_width=True)
with col2:
    fig2 = px.pie(df, names="city", values="total", title="Sales by City")
    st.plotly_chart(fig2, use_container_width=True)

st.dataframe(df.head())
