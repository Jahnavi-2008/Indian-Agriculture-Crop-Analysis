import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("cleaned_dataset.csv")

# 3.1 Data types and numerical columns
print("DATA TYPES")
print(df.dtypes)

num_cols = df.select_dtypes(include=np.number).columns
print("\nNUMERICAL COLUMNS")
print(list(num_cols))

# 3.2 Min-Max normalization
for col in num_cols:
    min_value = df[col].min()
    max_value = df[col].max()
    if max_value != min_value:
        df[col + "_Normalized"] = (df[col] - min_value) / (max_value - min_value)

# 3.3 Encoding a categorical column (label encoding)
cat_cols = df.select_dtypes(include=["object", "str"]).columns
print("\nCATEGORICAL COLUMNS")
print(list(cat_cols))

if len(cat_cols) > 0:
    first_cat = cat_cols[0]
    df[first_cat + "_Encoded"] = df[first_cat].astype("category").cat.codes
    print("\nEncoded column:", first_cat)

# 3.4 Derived column (example: change to a column from your data)
# df["Total"] = df["Column1"] + df["Column2"]

# Display transformed dataset
print("\nTRANSFORMED DATASET")
print(df.head())
print("\nNew shape:", df.shape)

# Save transformed dataset
df.to_csv("normalized_dataset.csv", index=False)
print("\nData Wrangling Completed Successfully!")
