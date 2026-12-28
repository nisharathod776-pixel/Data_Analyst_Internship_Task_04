
import pandas as pd

# Load original dataset
df = pd.read_csv("data/raw/retail-sales-raw (2).csv")

print("========== DATA QUALITY ASSESSMENT ==========")

# 1. Check duplicate records
print("\n1. DUPLICATE RECORDS")
print("Total duplicates:", df.duplicated().sum())

# 2. Check invalid dates
df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\n2. INVALID DATES")
print("Invalid dates:", df["date"].isna().sum())

# 3. Check missing selling prices
print("\n3. MISSING UNIT PRICES")
print("Missing prices:", df["unit_price"].isna().sum())

# 4. Check inconsistent category names
print("\n4. CATEGORY VALUES")
print(df["category"].value_counts(dropna=False))

print("\nUnique categories after removing extra spaces:")
print(df["category"].str.strip().str.title().unique())

# 5. Check invalid numerical values
print("\n5. INVALID NUMERICAL VALUES")
print("Zero or negative quantities:", (df["quantity"] <= 0).sum())
print("Zero or negative selling prices:",
      (df["unit_price"].dropna() <= 0).sum())
print("Zero or negative costs:", (df["unit_cost"] <= 0).sum())

# 6. Check return values
print("\n6. RETURN VALUES")
print(df["returned"].value_counts(dropna=False))

print("\n========== ASSESSMENT COMPLETED ==========")
