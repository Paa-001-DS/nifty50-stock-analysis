import os
import yaml
import pandas as pd

# Path to raw data
RAW_PATH = "data/raw"
OUTPUT_PATH = "data/csv_files"

all_records = []

# Loop through every month folder
for month_folder in sorted(os.listdir(RAW_PATH)):
    month_path = os.path.join(RAW_PATH, month_folder)
    if not os.path.isdir(month_path):
        continue

    # Loop through every YAML file in that month
    for yaml_file in sorted(os.listdir(month_path)):
        if not yaml_file.endswith(".yaml"):
            continue

        file_path = os.path.join(month_path, yaml_file)
        with open(file_path, "r") as f:
            records = yaml.safe_load(f)
            all_records.extend(records)

# Convert to DataFrame
df = pd.DataFrame(all_records)

# Clean column names
df.columns = [col.lower() for col in df.columns]

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Sort by ticker and date
df = df.sort_values(["ticker", "date"]).reset_index(drop=True)

# Save as one big CSV
df.to_csv(os.path.join(OUTPUT_PATH, "all_stocks.csv"), index=False)

print("✅ Done! CSV saved.")
print(f"Total rows: {len(df)}")
print(f"Stocks: {df['ticker'].nunique()}")
print(f"Date range: {df['date'].min()} to {df['date'].max()}")
print(df.head())