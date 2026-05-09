import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load data
df = pd.read_csv("data/results/stock_with_returns.csv")
summary = pd.read_csv("data/results/stock_summary.csv")
df["date"] = pd.to_datetime(df["date"])

os.makedirs("data/charts", exist_ok=True)

# Chart 1 - Top 10 stocks by average close price
plt.figure(figsize=(12, 6))
top10 = summary.sort_values("avg_close", ascending=False).head(10)
sns.barplot(data=top10, x="ticker", y="avg_close", hue="ticker", palette="Blues_r", legend=False)
plt.title("Top 10 Stocks by Average Close Price")
plt.xlabel("Stock")
plt.ylabel("Average Close Price (₹)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("data/charts/chart1_top10_avg_price.png")
plt.close()
print("✅ Chart 1 saved")

# Chart 2 - Top 10 best performing stocks
plt.figure(figsize=(12, 6))
top10_perf = summary.sort_values("avg_daily_return", ascending=False).head(10)
sns.barplot(data=top10_perf, x="ticker", y="avg_daily_return", hue="ticker", palette="Greens_r", legend=False)
plt.title("Top 10 Best Performing Stocks (Avg Daily Return %)")
plt.xlabel("Stock")
plt.ylabel("Avg Daily Return (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("data/charts/chart2_top10_performance.png")
plt.close()
print("✅ Chart 2 saved")

# Chart 3 - Volatility comparison
plt.figure(figsize=(14, 6))
vol = summary.sort_values("volatility", ascending=False)
sns.barplot(data=vol, x="ticker", y="volatility", hue="ticker", palette="Reds_r", legend=False)
plt.title("Stock Volatility Comparison (All 50 Stocks)")
plt.xlabel("Stock")
plt.ylabel("Volatility (Std of Daily Returns)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("data/charts/chart3_volatility.png")
plt.close()
print("✅ Chart 3 saved")

# Chart 4 - Price trend for top 5 stocks
plt.figure(figsize=(14, 6))
top5_tickers = summary.sort_values("avg_daily_return", ascending=False).head(5)["ticker"].tolist()
for ticker in top5_tickers:
    stock_data = df[df["ticker"] == ticker]
    plt.plot(stock_data["date"], stock_data["close"], label=ticker)
plt.title("Price Trend - Top 5 Performing Stocks")
plt.xlabel("Date")
plt.ylabel("Close Price (₹)")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("data/charts/chart4_price_trend.png")
plt.close()
print("✅ Chart 4 saved")

# Chart 5 - Volume heatmap (top 10 stocks)
plt.figure(figsize=(14, 6))
top10_tickers = summary.sort_values("avg_volume", ascending=False).head(10)["ticker"].tolist()
vol_data = df[df["ticker"].isin(top10_tickers)].copy()
vol_data["month"] = vol_data["date"].dt.to_period("M").astype(str)
pivot = vol_data.groupby(["ticker", "month"])["volume"].mean().unstack()
sns.heatmap(pivot, cmap="YlOrRd", fmt=".0f")
plt.title("Average Monthly Volume Heatmap (Top 10 Stocks)")
plt.xlabel("Month")
plt.ylabel("Stock")
plt.tight_layout()
plt.savefig("data/charts/chart5_volume_heatmap.png")
plt.close()
print("✅ Chart 5 saved")

print("\n🎉 All 5 charts saved in data/charts/")