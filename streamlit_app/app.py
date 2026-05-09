import streamlit as st
import pandas as pd
import sqlite3
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

# Page config
st.set_page_config(page_title="Nifty 50 Dashboard", layout="wide")
st.title("📈 Nifty 50 Stock Analysis Dashboard")

# Load data
@st.cache_data
def load_data():
    conn = sqlite3.connect("data/nifty50.db")
    df = pd.read_sql("SELECT * FROM stock_prices", conn)
    conn.close()
    df["date"] = pd.to_datetime(df["date"])
    return df

@st.cache_data
def load_summary():
    return pd.read_csv("data/results/stock_summary.csv")

df = load_data()
summary = load_summary()

# Sidebar
st.sidebar.header("🔍 Filters")
selected_stock = st.sidebar.selectbox("Select Stock", sorted(df["ticker"].unique()))

# Tab layout
tab1, tab2, tab3, tab4 = st.tabs(["📊 Overview", "📈 Stock Detail", "🏆 Rankings", "📋 Raw Data"])

with tab1:
    st.subheader("Market Overview")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Stocks", "50")
    col2.metric("Best Stock", "TRENT")
    col3.metric("Date Range", "Oct 2023 - Nov 2024")

    st.subheader("Top 10 Stocks by Average Price")
    top10 = summary.sort_values("avg_close", ascending=False).head(10)
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.bar(top10["ticker"], top10["avg_close"], color="steelblue")
    ax.set_xlabel("Stock")
    ax.set_ylabel("Avg Close Price (₹)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with tab2:
    st.subheader(f"📈 {selected_stock} - Price Trend")
    stock_df = df[df["ticker"] == selected_stock]

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(stock_df["date"], stock_df["close"], color="blue", linewidth=1.5)
    ax.set_xlabel("Date")
    ax.set_ylabel("Close Price (₹)")
    ax.set_title(f"{selected_stock} Close Price Over Time")
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

    col1, col2, col3 = st.columns(3)
    stock_info = summary[summary["ticker"] == selected_stock].iloc[0]
    col1.metric("Avg Close", f"₹{stock_info['avg_close']:.2f}")
    col2.metric("Avg Daily Return", f"{stock_info['avg_daily_return']:.2f}%")
    col3.metric("Volatility", f"{stock_info['volatility']:.2f}")

with tab3:
    st.subheader("🏆 Top 10 Best Performing Stocks")
    top_perf = summary.sort_values("avg_daily_return", ascending=False).head(10)
    st.dataframe(top_perf[["ticker", "avg_daily_return", "volatility", "avg_close"]].reset_index(drop=True))

    st.subheader("⚡ Top 10 Most Volatile Stocks")
    top_vol = summary.sort_values("volatility", ascending=False).head(10)
    st.dataframe(top_vol[["ticker", "volatility", "avg_daily_return"]].reset_index(drop=True))

with tab4:
    st.subheader("📋 Raw Stock Data")
    st.dataframe(df[df["ticker"] == selected_stock].reset_index(drop=True))