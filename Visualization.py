import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("cleaned_dataset.csv")
df = df[df["Production Units"] == "Tonnes"]

# 6.1 Histogram
plt.figure(figsize=(8, 5))
yield_data = df[df["Yield"] <= 10]["Yield"]
plt.hist(yield_data, bins=30, color="seagreen", edgecolor="black", label="Yield (t/ha)")
plt.axvline(yield_data.mean(), color="red", linestyle="--",
            label="Mean = " + str(round(yield_data.mean(), 2)))
plt.title("Distribution of Crop Yield (Yield up to 10)")
plt.xlabel("Yield (tonnes per hectare)")
plt.ylabel("Number of Records")
plt.legend()
plt.tight_layout()
plt.savefig("outputs/histogram.png")
plt.show()

# 6.2 Bar chart
top_states = df.groupby("State")["Production"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10, 6))
plt.bar(top_states.index, top_states.values / 1e9, color="steelblue", label="Production")
plt.title("Top 10 States by Total Crop Production")
plt.xlabel("State")
plt.ylabel("Production (Billion Tonnes)")
plt.xticks(rotation=45, ha="right")
plt.annotate("Highest: " + top_states.index[0],
             xy=(0, top_states.values[0] / 1e9),
             xytext=(2, top_states.values[0] / 1e9 * 0.9),
             arrowprops=dict(arrowstyle="->"))
plt.legend()
plt.tight_layout()
plt.savefig("outputs/bar_chart.png")
plt.show()

# 6.3 Line plot
year_prod = df.groupby("Year")["Production"].sum() / 1e9
plt.figure(figsize=(10, 5))
plt.plot(year_prod.index, year_prod.values, marker="o", color="darkorange", label="Total Production")
peak_year = year_prod.idxmax()
plt.annotate("Peak: " + peak_year, xy=(peak_year, year_prod.max()),
             xytext=(peak_year, year_prod.max() * 0.9),
             arrowprops=dict(arrowstyle="->"))
plt.title("Year-wise Total Crop Production")
plt.xlabel("Year")
plt.ylabel("Production (Billion Tonnes)")
plt.xticks(rotation=60)
plt.legend()
plt.tight_layout()
plt.savefig("outputs/line_plot.png")
plt.show()

# 6.4 Scatter plot
sample = df[(df["Area"] < 100000) & (df["Production"] < 2e6)].sample(2000, random_state=1)
plt.figure(figsize=(8, 6))
plt.scatter(sample["Area"], sample["Production"], alpha=0.5, color="purple",
            label="Records (sample of 2000)")
plt.title("Area vs Production")
plt.xlabel("Area (Hectare)")
plt.ylabel("Production (Tonnes)")
plt.legend()
plt.tight_layout()
plt.savefig("outputs/scatter_plot.png")
plt.show()

print("All charts saved in the outputs folder.")
