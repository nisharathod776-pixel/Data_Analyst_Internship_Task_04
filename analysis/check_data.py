
import pandas as pd

# Step 1: Load original dataset
df = pd.read_csv("data/raw/retail-sales-raw (2).csv")

# Step 2: Display first 5 records
print("\n========== FIRST 5 RECORDS ==========")
print(df.head())

# Step 3: Check rows and columns
print("\n========== DATASET SHAPE ==========")
print(df.shape)

# Step 4: Display column names
print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())

# Step 5: Check data types
print("\n========== DATA TYPES ==========")
print(df.dtypes)

# Step 6: Check missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Step 7: Dataset information
print("\n========== DATASET INFORMATION ==========")
df.info()
