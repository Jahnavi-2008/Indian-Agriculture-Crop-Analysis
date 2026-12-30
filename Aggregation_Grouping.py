import pandas as pd
import numpy as np

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

df = pd.read_csv("cleaned_dataset.csv")
df = df[df["Production Units"] == "Tonnes"]

# 5.1 Group by State
print("STATE-WISE PRODUCTION (Top 10)")
state_group = df.groupby("State")["Production"].agg(["sum", "mean", "count"])
print(state_group.sort_values("sum", ascending=False).head(10))

# 5.2 Group by Crop
print("\nCROP-WISE AVERAGE YIELD (Top 10)")
crop_group = df.groupby("Crop")["Yield"].agg(["mean", "max", "count"])
print(crop_group.sort_values("mean", ascending=False).head(10))

# Group by Season
print("\nSEASON-WISE AREA AND PRODUCTION")
print(df.groupby("Season")[["Area", "Production"]].sum())

# Group by Year
print("\nYEAR-WISE TOTAL PRODUCTION")
print(df.groupby("Year")["Production"].sum())
