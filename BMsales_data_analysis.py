"""
Blue Mart Retail Sales Analysis
Steps: load -> inspect -> clean -> validate -> merge -> analyse -> visualise
Place the 4 CSV files in the same folder (or change the paths below).
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. LOAD DATA
sdf = pd.read_csv("bm_sales.csv")       # sales transactions
pdf = pd.read_csv("bm_skus.csv")        # product / SKU details
stdf = pd.read_csv("bm_stores.csv")     # store details
idf = pd.read_csv("bm_inventory.csv")   # inventory snapshot

# 2. EXPLORATORY DATA ANALYSIS
print(sdf.head())
print(sdf.columns)
print(sdf.info())
print(sdf.shape)
print(sdf.describe().T)

# 3. DATA QUALITY ASSESSMENT
print(sdf.isnull().sum())
print("Duplicate rows:", sdf.duplicated().sum())

# 4. DATA CLEANING
sdf["date"] = pd.to_datetime(sdf["date"])
stdf["opening_date"] = pd.to_datetime(stdf["opening_date"])
idf["last_restock_date"] = pd.to_datetime(idf["last_restock_date"])
idf["snapshot_date"] = pd.to_datetime(idf["snapshot_date"])
sdf = sdf.drop_duplicates()

# 5. DATA CONSISTENCY CHECKS
print(pdf["category"].unique())
pdf["category"] = pdf["category"].str.strip()   # fixed: use .str.strip() on a column

# 6. JOIN THE TABLES (left joins on the key columns)
df = pd.merge(sdf, pdf, on="sku_id", how="left")
df = pd.merge(df, stdf, on="store_id", how="left")
df["Profit"] = df["total_value"] - (df["cost_price"] * df["quantity"])
df.to_excel("Blue_Mart_Retail_Data.xlsx", index=False)

# 7. BUSINESS QUESTIONS
# Q1. How do sales change over time?
monthly_sales = df.groupby(df["date"].dt.to_period("M"))["total_value"].sum()
monthly_sales.index = monthly_sales.index.astype(str)

plt.figure(figsize=(12, 5))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o", color="blue")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales Value")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

# Q2. Which categories generate the highest sales and profit?
categories_performance = (
    df.groupby("category")
    .agg(total_sales=("total_value", "sum"), total_profit=("Profit", "sum"))
    .sort_values("total_sales", ascending=False)
)
x = np.arange(len(categories_performance))
width = 0.35
plt.figure(figsize=(11, 5))
plt.bar(x - width / 2, categories_performance["total_sales"], width=width, label="Total Sales", color="blue")
plt.bar(x + width / 2, categories_performance["total_profit"], width=width, label="Total Profit", color="orange")
plt.xticks(x, categories_performance.index, rotation=90)
plt.ylabel("Amount")
plt.xlabel("Categories")
plt.title("Category Wise Sales vs Profit")
plt.legend()
plt.tight_layout()
plt.show()

# Q3. Which products are the most profitable?
product_per = (
    df.groupby("subcategory")
    .agg(total_sales=("total_value", "sum"), total_profit=("Profit", "sum"))
    .sort_values("total_profit", ascending=False)
)
top10_profitable = product_per.head(10)
print(top10_profitable)

plt.figure(figsize=(11, 5))
plt.bar(top10_profitable.index, top10_profitable["total_profit"], color="green")
plt.xlabel("Subcategory")
plt.ylabel("Total Profit")
plt.title("Top 10 Profitable Subcategories")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

# Q4. Which cities and stores perform best?
store_performance = df.groupby("store_name")["total_value"].sum().sort_values(ascending=False)
cities_performance = df.groupby("city")["total_value"].sum().sort_values(ascending=False)

plt.figure(figsize=(11, 5))
plt.bar(store_performance.index, store_performance.values, color="gold")
plt.xlabel("Stores")
plt.ylabel("Total Value")
plt.xticks(rotation=90)
plt.title("Store Performance")
plt.tight_layout()
plt.show()

plt.figure(figsize=(11, 5))
plt.bar(cities_performance.index, cities_performance.values, color="orange")
plt.xlabel("Cities")
plt.ylabel("Total Value")
plt.xticks(rotation=90)
plt.title("City Performance")
plt.tight_layout()
plt.show()

# Q5. Which sales channel contributes the most revenue?
channel_perf = df.groupby("channel")["total_value"].sum().sort_values(ascending=False)
print(channel_perf)

plt.figure(figsize=(11, 5))
plt.bar(channel_perf.index, channel_perf.values, color="blue")
plt.xlabel("Channel")
plt.ylabel("Total Value")
plt.xticks(rotation=90)
plt.title("Channel Performance")
plt.tight_layout()
plt.show()

# 8. AD-HOC QUESTIONS
# Ad-hoc 1. Which high-sales products are at risk of stock-out?
product_sales = df.groupby("sku_id")["quantity"].sum().reset_index()
risk_df = pd.merge(product_sales, idf, on="sku_id", how="left")
high_sales_low_stock = risk_df[
    (risk_df["quantity"] > risk_df["quantity"].median())
    & (risk_df["stock_on_hand"] < risk_df["stock_on_hand"].median())
]
print(high_sales_low_stock)

# Ad-hoc 2. Which products have fallen below their reorder point?
low_stocks = idf[idf["stock_on_hand"] < idf["reorder_point"]]
print(low_stocks)

# Ad-hoc 3. Which products have high sales but low profit?
product_summary = df.groupby("sku_name").agg(
    total_sales=("total_value", "sum"), total_profit=("Profit", "sum")
)
high_sales_low_profit = product_summary[
    (product_summary["total_sales"] > product_summary["total_sales"].median())
    & (product_summary["total_profit"] < product_summary["total_profit"].median())
]
print(high_sales_low_profit)
