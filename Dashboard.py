import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px

st.set_page_config(page_title="NovaMart Dashboard",layout="wide")
st.title("**NovaMart Dashboard - Fathima Thamanna**")
@st.cache_data
def load_data():
    return pd.read_csv("novamart_clean.csv")

df = load_data()

st.sidebar.header("Filters")

category = st.sidebar.multiselect(
    "category",
    options=df["category_y"].unique(),default=df["category_y"].unique())
month = st.sidebar.selectbox("Month", ["All"] + list(df["order_month"].unique()))
filtered_df = df[df["category_y"].isin(category)]

if month != "All":
    filtered_df = filtered_df[filtered_df["order_month"] == month]

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Sales",
    f"${filtered_df['sales'].sum():,.2f}"
)

col2.metric(
    "Total Orders",
    filtered_df["order_id"].nunique()
)

col3.metric(
    "Average Order Value",
    f"${filtered_df['sales'].mean():,.2f}"
)
st.subheader("Sales by Category")

sales_cat = filtered_df.groupby("category_y")["sales"].sum()

st.bar_chart(sales_cat)


st.subheader("Top 10 Sub-Categories")

top_sub = (
    filtered_df.groupby("sub_category_y")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig, ax = plt.subplots(figsize=(8,5))
top_sub.plot(kind="barh", ax=ax)
ax.set_xlabel("Sub Category")
ax.set_ylabel("Sales")

st.pyplot(fig)

st.subheader("Monthly Sales Trend")

monthly_sales = filtered_df.groupby("order_month")["sales"].sum()

st.line_chart(monthly_sales)

st.subheader("Sub-Category Sales & Profit")

sub_table = (
    filtered_df.groupby("sub_category_y")[["sales", "profit"]]
    .sum()
    .sort_values(by="sales", ascending=False)
    .reset_index()
)

st.dataframe(sub_table)

sales_90 = np.percentile(filtered_df["sales"], 90)

st.subheader("Sales Alert")

if filtered_df["sales"].max() > sales_90:
    st.success(f"High Sales Alert! 90th Percentile = ${sales_90:,.2f}")
else:
    st.info("Sales are within the normal range.")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Data",
    data=csv,
    file_name="filtered_novamart_data.csv",
    mime="text/csv"
)