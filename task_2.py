import pandas as pd
import numpy as np

# Load the original dataset
df = pd.read_csv("India Agriculture Crop Production.csv")

# Missing values and shape BEFORE cleaning
print("MISSING VALUES BEFORE CLEANING")
print(df.isnull().sum())
print("Rows before cleaning:", df.shape[0])
print("Duplicate rows found:", df.duplicated().sum())

# 2.2 Remove duplicate records
df = df.drop_duplicates()

# 2.1 Handle missing values
for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())

text_cols = df.select_dtypes(include=["object", "str"]).columns

for col in text_cols:
    df[col] = df[col].fillna("Unknown")

# 2.3 Ensure data consistency: remove extra spaces
for col in text_cols:
    df[col] = df[col].str.strip()

# Display cleaned dataset
print("\nCLEANED DATASET")
print(df.head())

# Verify AFTER cleaning
print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())
print("Rows after cleaning:", df.shape[0])
print("Duplicate rows remaining:", df.duplicated().sum())

# Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)
print("\nData Cleaning Completed Successfully!")
