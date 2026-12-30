import pandas as pd
import numpy as np

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# Load cleaned dataset
df = pd.read_csv("cleaned_dataset.csv")

# 4.1 Selecting relevant data
num_cols = df.select_dtypes(include=np.number).columns
print("AVAILABLE NUMERICAL COLUMNS")
for col in num_cols:
    print("-", col)

# Select a few relevant columns (the first three columns, or edit with your own names)
selected = df.iloc[:, :3]
print("\nSELECTED COLUMNS")
print(selected.head())

# 4.2 Applying logical conditions for filtering
column = input("\nEnter a numerical column name to filter: ")
min_val = float(input("Enter minimum value: "))
max_val = float(input("Enter maximum value: "))

filtered = df[(df[column] >= min_val) & (df[column] <= max_val)]
print("\nRecords matching the condition:", len(filtered))

# Extra NumPy-based condition: label rows as High / Low using the median
median_val = df[column].median()
df["Level"] = np.where(df[column] >= median_val, "High", "Low")
print("\nHigh/Low labels added based on median of", column)
print(df[[column, "Level"]].head())

# 4.3 Setting and resetting the index
filtered = filtered.reset_index(drop=True)
print("\nFILTERED DATA WITH RESET INDEX")
print(filtered.head())

# Meaningful index example (replace "ID_COLUMN" with a unique column from your data)
# indexed = df.set_index("ID_COLUMN")
# print(indexed.head())
# print(indexed.loc[some_id_value])

# Save filtered data
filtered.to_csv("filtered_dataset.csv", index=False)
print("\nFiltering and Indexing Completed Successfully!")
