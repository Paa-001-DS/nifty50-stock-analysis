# Nifty 50 Stock Analysis Project

## Project Overview
Analysis of Nifty 50 stocks from October 2023 to November 2024.

## Skills Used
Python, Pandas, SQL, Streamlit, Matplotlib, Seaborn, Data Cleaning, Visualization

## Dataset
- 50 Nifty stocks
- 14 months of daily data
- 14,200 total records

## Project Structure
- data/raw/ — Original YAML files
- data/csv_files/ — Cleaned CSV data
- data/results/ — Analysis results
- data/charts/ — Saved charts
- scripts/ — Python scripts
- streamlit_app/ — Dashboard

## How to Run
pip install -r requirements.txt
python scripts/step1_yaml_to_csv.py
python scripts/step2_load_to_db.py
python scripts/step3_analysis.py
python scripts/step4_visualizations.py
streamlit run streamlit_app/app.py

## Key Findings
- Best Performing Stock: TRENT (0.44% avg daily return)
- Most Volatile Stock: ADANIENT (2.86% volatility)
- Highest Priced Stock: MARUTI (~₹12,000 avg)# Nifty 50 Stock Analysis
