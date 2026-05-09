import pandas as pd
import sqlite3
import os

# Load the CSV we created in step 1
df = pd.read_csv("data/csv_files/all_stocks.csv")

# Connect to SQLite database (creates file automatically)
conn = sqlite3.connect("data/nifty50.db")

# Save data into database table
df.to_sql("stock_prices", conn, if_exists="replace", index=False)

print("✅ Data loaded into database!")
print(f"Total rows: {len(df)}")

# Test - read it back
test = pd.read_sql("SELECT * FROM stock_prices LIMIT 5", conn)
print(test)

conn.close()