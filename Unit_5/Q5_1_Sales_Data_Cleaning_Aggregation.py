# Name: Abhinav Kumar | Roll No.: RU-25-10043 | Unit: 5 | Question: 5.1
"""Clean sales transactions and create grouped summaries using pandas."""

import pandas as pd
import numpy as np

data = [
    [1001, "2026-11-01", "North", "Electronics", "Mouse", 4, 500],
    [1002, "2026-11-02", "South", "Stationery", "Notebook", 10, 60],
    [1003, "2026-11-03", "East", "Electronics", "Keyboard", 2, 1200],
    [1004, "2026-11-04", "West", "Home", "Bottle", 5, 250],
    [1005, "2026-11-05", "North", "Stationery", "Pen", 20, 15],
    [1006, "2026-11-06", "South", "Electronics", "Headphones", 3, 1500],
    [1007, "2026-11-07", "East", "Home", "Lamp", 2, 800],
    [1008, "2026-11-08", "West", "Stationery", "Folder", 8, 40],
    [1009, "2026-11-09", "North", "Electronics", "Mouse", np.nan, 500],
    [1010, "2026-11-10", "South", "Home", "Mug", 6, np.nan],
    [1011, "2026-11-11", "East", "Stationery", "Pen", 12, 15],
    [1012, "2026-11-12", "West", "Electronics", "Webcam", 2, 1800],
    [1013, "2026-11-13", "North", "Home", "Clock", 3, 650],
    [1014, "2026-11-14", "South", "Stationery", "Notebook", 15, 60],
    [1015, "2026-11-15", "East", "Electronics", "Keyboard", 1, 1200],
    [1001, "2026-11-01", "North", "Electronics", "Mouse", 4, 500],
    [1002, "2026-11-02", "South", "Stationery", "Notebook", 10, 60],
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df.to_csv("sales_raw.csv", index=False)

print("--- ORIGINAL DATA ---")
print(df.to_string(index=False))
df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# Series arithmetic and index alignment demonstration
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Aligned_Total"] = units.mul(prices, fill_value=0)

print("\n--- CLEANED DATA ---")
print(df.to_string(index=False))
print("\nUsing loc (North region):")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
print("\nUsing iloc (first five rows):")
print(df.iloc[:5])
print("\nGrouped by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nGrouped by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:")
print(df["Total_Sales"].describe())
df.to_csv("sales_cleaned.csv", index=False)
print("\nSaved sales_raw.csv and sales_cleaned.csv.")
