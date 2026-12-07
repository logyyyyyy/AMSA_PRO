import pandas as pd


df = pd.read_excel("Retail_Analysis.xlsx", sheet_name="Sales Table")


df.columns = df.columns.str.strip()
df = df.dropna(subset=["Total Units"])


df["Total Sales"] = df["Total Units"] * df["Sale Price"]


df["Total Cost"] = df["Total Units"] * df["Cost Price"]

df["Profit"] = df["Total Sales"] - df["Total Cost"]


print("Retail Analysis Report")
print("Total Units Sold:", df["Total Units"].sum())
print("Total Sales:", df["Total Sales"].sum())
print("Total Cost:", df["Total Cost"].sum())
print("Total Profit:", df["Profit"].sum())


print("\nSales by Category:")
print(df.groupby("Category")["Total Sales"].sum())