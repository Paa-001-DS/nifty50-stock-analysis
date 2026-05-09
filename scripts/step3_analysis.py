import pandas as pd
import sqlite3

# Load data from database
conn = sqlite3.connect("data/nifty50.db")
df = pd.read_sql("SELECT * FROM stock_prices", conn)
conn.close()

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# 1. Daily Returns for each stock
df = df.sort_values(["ticker", "date"])
df["daily_return"] = df.groupby("ticker")["close"].pct_change() * 100

# 2. Summary statistics per stock
summary = df.groupby("ticker").agg(
    avg_close=("close", "mean"),
    max_close=("close", "max"),
    min_close=("close", "min"),
    avg_volume=("volume", "mean"),
    avg_daily_return=("daily_return", "mean"),
    volatility=("daily_return", "std")
).round(2).reset_index()

# 3. Top 5 best performing stocks
top5 = summary.sort_values("avg_daily_return", ascending=False).head(5)
print("🏆 Top 5 Best Performing Stocks:")
print(top5[["ticker", "avg_daily_return", "volatility"]])

# 4. Top 5 most volatile stocks
volatile5 = summary.sort_values("volatility", ascending=False).head(5)
print("\n⚡ Top 5 Most Volatile Stocks:")
print(volatile5[["ticker", "volatility"]])

# 5. Save results
summary.to_csv("data/results/stock_summary.csv", index=False)
df.to_csv("data/results/stock_with_returns.csv", index=False)

print("\n✅ Analysis done! Results saved.")