import pandas as pd
import glob
import os

# Load only the 10 provided CSV datasets
all_files = sorted(glob.glob("data/raw/*.csv"))
files = [f for f in all_files if "live_nav" not in f]

print(f"Total provided CSV files found: {len(files)}")

for file in files:
    print("\n" + "=" * 80)
    print("File:", os.path.basename(file))

    df = pd.read_csv(file)

    print("\nShape:", df.shape)
    print("\nData Types:\n", df.dtypes)
    print("\nHead:\n", df.head())
    print("\nMissing Values:\n", df.isnull().sum())

# Fund Master Exploration
fund_file = [f for f in files if "01_fund_master" in f][0]
nav_file = [f for f in files if "02_nav_history" in f][0]

fund_master = pd.read_csv(fund_file)
nav_history = pd.read_csv(nav_file)

print("\n" + "=" * 80)
print("--- Fund Master Exploration ---")
print("Fund Master Columns:", list(fund_master.columns))
print("NAV History Columns:", list(nav_history.columns))

for col in fund_master.columns:
    if any(word in col.lower() for word in ["fund_house", "category", "sub", "risk"]):
        print(f"\nUnique {col}:")
        print(fund_master[col].unique())

# Validate AMFI Codes
fund_code_col = [c for c in fund_master.columns if "code" in c.lower()][0]
nav_code_col = [c for c in nav_history.columns if "code" in c.lower()][0]

fund_codes = set(fund_master[fund_code_col].unique())
nav_codes = set(nav_history[nav_code_col].unique())
missing_codes = fund_codes - nav_codes

print("\n--- AMFI Code Validation ---")
print("Codes in fund_master:", len(fund_codes))
print("Codes in nav_history:", len(nav_codes))
print("Missing in nav_history:", missing_codes)

# Data Quality Summary
with open("reports/data_quality_summary.txt", "w") as f:
    f.write("Data Quality Summary - Day 1\n\n")
    f.write(f"Total provided CSV files loaded: {len(files)}\n")
    f.write(f"Fund master shape: {fund_master.shape}\n")
    f.write(f"NAV history shape: {nav_history.shape}\n\n")
    f.write(f"AMFI codes in fund_master: {len(fund_codes)}\n")
    f.write(f"AMFI codes in nav_history: {len(nav_codes)}\n")
    f.write(f"Missing codes in nav_history: {missing_codes}\n\n")
    f.write("Anomalies noted:\n")
    f.write("1. Scheme names returned by mfapi.in for some given codes do not match the scheme names mentioned in the task.\n")
    f.write("2. Missing values checked for all datasets using isnull().sum().\n\n")
    f.write(f"Missing values in fund_master:\n{fund_master.isnull().sum()}\n\n")
    f.write(f"Missing values in nav_history:\n{nav_history.isnull().sum()}\n")

print("\nSaved: reports/data_quality_summary.txt")
print("Data ingestion complete!")