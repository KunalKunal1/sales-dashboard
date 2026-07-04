"""
Sales Performance Dashboard
Interactive Streamlit dashboard for retail sales analytics.
"""

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Sales Performance Dashboard", layout="wide")
st.title("📊 Sales Performance Dashboard")
st.caption("Interactive retail analytics — Python, Pandas & Streamlit")


@st.cache_data
def load_data():
    df = pd.read_csv("data/superstore_sales.csv", parse_dates=["Order Date", "Ship Date"])
    return df


df = load_data()

# ----------------------------------------------------------------------
# Sidebar filters
# ----------------------------------------------------------------------
st.sidebar.header("Filters")

min_date, max_date = df["Order Date"].min(), df["Order Date"].max()
date_range = st.sidebar.date_input(
    "Order date range", value=(min_date, max_date), min_value=min_date, max_value=max_date
)

regions = st.sidebar.multiselect("Region", options=sorted(df["Region"].unique()), default=list(df["Region"].unique()))
categories = st.sidebar.multiselect("Category", options=sorted(df["Category"].unique()), default=list(df["Category"].unique()))
segments = st.sidebar.multiselect("Customer Segment", options=sorted(df["Customer Segment"].unique()), default=list(df["Customer Segment"].unique()))

if isinstance(date_range, tuple) and len(date_range) == 2:
    start, end = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1])
else:
    start, end = min_date, max_date

mask = (
    (df["Order Date"] >= start)
    & (df["Order Date"] <= end)
    & (df["Region"].isin(regions))
    & (df["Category"].isin(categories))
    & (df["Customer Segment"].isin(segments))
)
fdf = df[mask]

if fdf.empty:
    st.warning("No data for the selected filters.")
    st.stop()

# ----------------------------------------------------------------------
# KPI cards
# ----------------------------------------------------------------------
total_sales = fdf["Sales"].sum()
total_profit = fdf["Profit"].sum()
margin = total_profit / total_sales * 100 if total_sales else 0
order_count = fdf["Order ID"].nunique()

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Sales", f"${total_sales:,.0f}")
k2.metric("Total Profit", f"${total_profit:,.0f}")
k3.metric("Profit Margin", f"{margin:.1f}%")
k4.metric("Orders", f"{order_count:,}")

st.divider()

# ----------------------------------------------------------------------
# Charts row 1
# ----------------------------------------------------------------------
c1, c2 = st.columns(2)

with c1:
    st.subheader("Sales & Profit by Region")
    region_summary = fdf.groupby("Region")[["Sales", "Profit"]].sum().sort_values("Sales", ascending=False)
    fig, ax = plt.subplots(figsize=(5, 4))
    region_summary.plot(kind="bar", ax=ax, color=["#1f77b4", "#ff7f0e"])
    ax.set_ylabel("USD")
    ax.grid(alpha=0.3, axis="y")
    st.pyplot(fig)

with c2:
    st.subheader("Monthly Sales Trend")
    monthly = fdf.set_index("Order Date").resample("ME")["Sales"].sum()
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.plot(monthly.index, monthly.values, marker="o", color="#2ca02c")
    ax.set_ylabel("Sales (USD)")
    ax.grid(alpha=0.3)
    fig.autofmt_xdate()
    st.pyplot(fig)

# ----------------------------------------------------------------------
# Charts row 2
# ----------------------------------------------------------------------
c3, c4 = st.columns(2)

with c3:
    st.subheader("Profit by Sub-Category")
    sub_summary = fdf.groupby("Sub-Category")["Profit"].sum().sort_values()
    colors = ["#d62728" if v < 0 else "#2ca02c" for v in sub_summary.values]
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.barh(sub_summary.index, sub_summary.values, color=colors)
    ax.set_xlabel("Profit (USD)")
    ax.grid(alpha=0.3, axis="x")
    st.pyplot(fig)

with c4:
    st.subheader("Discount vs. Average Profit")
    bins = [0, 0.1, 0.2, 0.3, 1.0]
    labels = ["0-10%", "10-20%", "20-30%", "30%+"]
    fdf_bucketed = fdf.copy()
    fdf_bucketed["Discount Bracket"] = pd.cut(fdf_bucketed["Discount"], bins=bins, labels=labels, include_lowest=True)
    bucket_summary = fdf_bucketed.groupby("Discount Bracket", observed=True)["Profit"].mean()
    fig, ax = plt.subplots(figsize=(5, 4))
    colors = ["#2ca02c" if v >= 0 else "#d62728" for v in bucket_summary.values]
    ax.bar(bucket_summary.index.astype(str), bucket_summary.values, color=colors)
    ax.set_ylabel("Avg Profit per Order (USD)")
    ax.axhline(0, color="black", linewidth=0.8)
    ax.grid(alpha=0.3, axis="y")
    st.pyplot(fig)

st.divider()

# ----------------------------------------------------------------------
# Key insight callout
# ----------------------------------------------------------------------
worst_sub = fdf.groupby("Sub-Category")["Profit"].sum().idxmin()
worst_profit = fdf.groupby("Sub-Category")["Profit"].sum().min()
high_disc_profit = fdf[fdf["Discount"] >= 0.3]["Profit"].mean()

st.subheader("🔍 Key Insight")
st.write(
    f"**{worst_sub}** is the least profitable sub-category in the current filter "
    f"(${worst_profit:,.0f} total profit). Orders discounted **30% or more** average "
    f"**${high_disc_profit:,.0f} profit per order** — discounting strategy is a strong "
    f"candidate for review."
)

with st.expander("View raw filtered data"):
    st.dataframe(fdf, use_container_width=True)

st.caption("Built with Streamlit & Pandas. Data is synthetic, generated for demo purposes.")
