import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv("India Agriculture Crop Production.csv")

# Generate final report
with open("Crop_Production_Report.txt", "w") as f:

    f.write("INDIA AGRICULTURE CROP PRODUCTION ANALYSIS\n")
    f.write("------------------------------------------\n\n")

    f.write("1. DATASET INFORMATION\n")
    f.write("Total Records: " + str(len(df)) + "\n")
    f.write("Total Columns: " + str(len(df.columns)) + "\n")
    f.write("Column Names: " + str(list(df.columns)) + "\n\n")

    f.write("2. MISSING VALUES\n")
    f.write(str(df.isnull().sum()) + "\n\n")

    f.write("3. STATISTICAL SUMMARY\n")
    f.write(str(df.describe()) + "\n\n")

    f.write("4. KEY OBSERVATIONS\n")
    f.write("Number of States: " + str(df["State"].nunique()) + "\n")
    f.write("Number of Crops: " + str(df["Crop"].nunique()) + "\n")
    f.write("Most Frequent Crop: " + str(df["Crop"].value_counts().idxmax()) + "\n")
    f.write("Most Frequent Season: " + str(df["Season"].value_counts().idxmax()) + "\n\n")

    f.write("5. FINAL OBSERVATION\n")
    f.write(
        "The crop production dataset was processed and analyzed "
        "using Python libraries such as Pandas, NumPy and Matplotlib. "
        "Data cleaning, normalization, filtering, grouping "
        "and visualization techniques were applied to "
        "understand agricultural production patterns.\n"
    )

print("Final Report Generated Successfully!")
print("Saved as Crop_Production_Report.txt")
