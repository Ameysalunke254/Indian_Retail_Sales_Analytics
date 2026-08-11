import streamlit as st
import pandas as pd

# Load dataset
df = pd.read_csv("Indian_Retail_Sales_10K.csv")

# Page configuration
st.set_page_config(
    page_title="Indian Retail Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("🇮🇳 Indian Retail Sales Analytics")
st.markdown("### Sales & Profit Dashboard")

# Calculate KPIs
total_sales = df["Sales_Amount"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order_ID"].nunique()
average_order_value = total_sales / total_orders

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Total Sales", f"₹{total_sales:,.0f}")
col2.metric("📈 Total Profit", f"₹{total_profit:,.0f}")
col3.metric("🧾 Total Orders", f"{total_orders:,}")
col4.metric("🛒 Average Order Value", f"₹{average_order_value:,.0f}")

# Sales by Category
category_sales = (
    df.groupby("Category")["Sales_Amount"]
    .sum()
    .sort_values(ascending=False)
)

st.subheader("📊 Sales by Category")

st.bar_chart(category_sales)

# Monthly Sales Trend
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales_Amount"].sum()

# City Sales
city_sales = (
    df.groupby("City")["Sales_Amount"]
    .sum()
    .sort_values(ascending=False)
)

# Two-column layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Monthly Sales Trend")
    st.line_chart(monthly_sales)

with col2:
    st.subheader("🏙️ Sales by City")
    st.bar_chart(city_sales)

# Top 10 Products
top_products = (
    df.groupby("Product")["Sales_Amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.subheader("🏆 Top 10 Products by Sales")

st.bar_chart(top_products)

# Category Filter
st.subheader("🔎 Filter Sales by Category")

categories = ["All Categories"] + sorted(df["Category"].unique().tolist())

selected_category = st.selectbox(
    "Select Category",
    categories
)

if selected_category == "All Categories":
    filtered_df = df
else:
    filtered_df = df[df["Category"] == selected_category]

st.write(f"Showing {len(filtered_df):,} transactions")

filtered_sales = (
    filtered_df.groupby("City")["Sales_Amount"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(filtered_sales)

# Payment Method Analysis
payment_counts = df["Payment_Method"].value_counts()

st.subheader("💳 Orders by Payment Method")

st.bar_chart(payment_counts)