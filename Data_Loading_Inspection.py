import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv("India Agriculture Crop Production.csv")

# First five records
print("FIRST FIVE RECORDS")
print(df.head())

# Dataset information
print("\nDATASET INFORMATION")
print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])
print("Column Names:", list(df.columns))
df.info()

# Statistical description
print("\nSTATISTICAL DESCRIPTION")
print(df.describe())

# Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Total missing values using NumPy
total_missing = np.sum(df.isnull().values)
print("\nTotal Missing Values:", total_missing)
