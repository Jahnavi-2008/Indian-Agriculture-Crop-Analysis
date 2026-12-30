import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="India Agriculture Crop Production Analysis", layout="wide")

st.title("India Agriculture Crop Production Analysis")
st.write("Analyze crop production data using NumPy, Pandas and Matplotlib")

# ---------------------------------------------------------------
# Dataset Upload
# ---------------------------------------------------------------
file = st.file_uploader("Upload Crop Production Dataset", type=["csv"])

if file is None:
    st.info("Please upload the India Agriculture Crop Production CSV file.")
    st.stop()

df = pd.read_csv(file)

# ---------------------------------------------------------------
# Task 1: Data Loading and Inspection
# ---------------------------------------------------------------
st.header("1. Data Loading and Inspection")

col1, col2 = st.columns(2)
col1.metric("Rows", df.shape[0])
col2.metric("Columns", df.shape[1])

st.write("First Five Records")
st.dataframe(df.head())

st.write("Column Names:", list(df.columns))

st.write("Statistical Description")
st.dataframe(df.describe())

st.write("Missing Values")
st.dataframe(df.isnull().sum().rename("Missing Values"))
st.write("Total Missing Values:", int(np.sum(df.isnull().values)))

# ---------------------------------------------------------------
# Task 2: Data Cleaning
# ---------------------------------------------------------------
st.header("2. Data Cleaning")

rows_before = len(df)
df = df.drop_duplicates()
st.write("Duplicate Records Removed:", rows_before - len(df))

for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())

for col in df.select_dtypes(exclude="number").columns:
    df[col] = df[col].fillna("Unknown")

st.write("Missing Values After Cleaning:", int(df.isnull().sum().sum()))
st.write("Cleaned Dataset")
st.dataframe(df.head())

# Column lists used by the remaining tasks
num_cols = list(df.select_dtypes(include="number").columns)
cat_cols = list(df.select_dtypes(exclude="number").columns)

# ---------------------------------------------------------------
# Task 3: Data Wrangling (Min-Max Normalization)
# ---------------------------------------------------------------
st.header("3. Data Wrangling")

norm_col = st.selectbox("Select Column to Normalize", num_cols)
min_value = df[norm_col].min()
max_value = df[norm_col].max()

if max_value != min_value:
    df[norm_col + "_Normalized"] = (df[norm_col] - min_value) / (max_value - min_value)

st.write("Transformed Dataset")
st.dataframe(df.head())

# ---------------------------------------------------------------
# Task 4: Filtering and Indexing
# ---------------------------------------------------------------
st.header("4. Filtering and Indexing")

filter_col = st.selectbox("Select Numerical Column for Filtering", num_cols, key="filter")
low = float(df[filter_col].min())
high = float(df[filter_col].max())

if low < high:
    min_val, max_val = st.slider("Select Range", low, high, (low, high))
    filtered = df[(df[filter_col] >= min_val) & (df[filter_col] <= max_val)]
else:
    filtered = df

filtered = filtered.reset_index(drop=True)

st.write("Total Filtered Records:", len(filtered))
st.dataframe(filtered.head(100))

# ---------------------------------------------------------------
# Task 5: Aggregation and Grouping
# ---------------------------------------------------------------
st.header("5. Aggregation and Grouping")

group_col = st.selectbox("Select Category for Grouping", cat_cols)
value_col = st.selectbox("Select Numerical Column for Average", num_cols, key="group")

result = df.groupby(group_col)[value_col].mean().sort_values(ascending=False)

st.write("Average Values by Category")
st.dataframe(result.head(20))

# ---------------------------------------------------------------
# Task 6: Data Visualization
# ---------------------------------------------------------------
st.header("6. Data Visualization")

left, right = st.columns(2)

# Histogram
with left:
    hist_col = st.selectbox("Select Column for Histogram", num_cols, key="hist")
    fig, ax = plt.subplots()
    ax.hist(df[hist_col].dropna(), bins=10, edgecolor="black")
    ax.set_title("Distribution of " + hist_col)
    ax.set_xlabel(hist_col)
    ax.set_ylabel("Frequency")
    st.pyplot(fig)
    plt.close(fig)

# Bar chart
with right:
    bar_col = st.selectbox("Select Category for Bar Chart", cat_cols, key="bar")
    counts = df[bar_col].value_counts().head(10)
    fig, ax = plt.subplots()
    counts.plot(kind="bar", ax=ax)
    ax.set_title("Top 10 Categories in " + bar_col)
    ax.set_xlabel(bar_col)
    ax.set_ylabel("Number of Records")
    plt.xticks(rotation=45, ha="right")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

# ---------------------------------------------------------------
# Final Analysis
# ---------------------------------------------------------------
st.header("7. Final Analysis")
st.write("Total Records:", len(df))
st.success("Dataset Analysis Completed Successfully!")