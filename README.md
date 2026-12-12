# Blue Mart Retail Analysis

An end-to-end retail analytics project: raw Kaggle data, cleaned and analysed in **Python**, and turned into an interactive, three-view dashboard in **Power BI**.

## 1. Project Overview
Blue Mart is a multi-channel retailer operating stores in Abu Dhabi, Dubai and Sharjah, and selling through Store, Website, MobileApp, Amazon.ae and Noon. This project answers core business questions on sales, profit, stores, cities and channels, plus ad-hoc inventory and profitability questions, and presents the results in a dashboard built for business users.

## 2. Business Questions
**Core questions**
1. How do sales change over time?
2. Which categories generate the highest sales and profit?
3. Which products are the most profitable?
4. Which cities and stores are performing best?
5. Which sales channel contributes the most revenue?

**Ad-hoc questions**
1. Which high-sales products are at risk of stock-out?
2. Which products have fallen below their reorder point?
3. Which products have high sales but low profit?

## 3. Dataset
Downloaded from Kaggle (messy, raw data). It is not uploaded here; download it yourself and place the CSV files in the `data/` folder.

| File | Content |
|---|---|
| `bm_sales.csv` | Sales transactions (date, sku, store, channel, quantity, total value, customer) |
| `bm_skus.csv` | Product details (SKU, category, subcategory, cost price) |
| `bm_stores.csv` | Store details (store name, city, opening date) |
| `bm_inventory.csv` | Inventory snapshot (stock on hand, reorder point, restock date) |

## 4. Tools and Skills
- **Python**: pandas, NumPy, Matplotlib
- **Power BI**: data modelling, DAX, bookmarks, slicers, custom theme and canvas background
- **Excel**: cleaned and merged data export
- **Skills**: data cleaning, EDA, data modelling, KPI design, data storytelling

## 5. Workflow
1. **Data collection:** downloaded 4 raw CSV files from Kaggle.
2. **Exploratory analysis:** `head`, `columns`, `info`, `shape` and `describe` on every table.
3. **Data quality assessment:** checked missing values and duplicate rows.
4. **Data cleaning:** converted date columns to datetime and removed duplicate rows.
5. **Consistency checks:** reviewed unique categories and trimmed whitespace.
6. **Data integration:** left-joined sales to SKUs on `sku_id`, then to stores on `store_id`.
7. **Feature engineering:** created `Profit = total_value - (cost_price x quantity)`.
8. **Analysis and visualisation:** answered the 5 business questions with Matplotlib charts.
9. **Ad-hoc analysis:** stock-out risk, below reorder point, and high sales with low profit.
10. **Dashboard:** built the data model, DAX measures, visuals and bookmarks in Power BI.

## 6. Python Code
Full script: [`BMsales_data_analysis.py`](https://github.com/Spidey3332/Blue-Mart-Retail-Analysis/blob/main/BMsales_data_analysis.py). Key snippets:

```python
# Cleaning
sdf["date"] = pd.to_datetime(sdf["date"])
sdf = sdf.drop_duplicates()
pdf["category"] = pdf["category"].str.strip()

# Join tables
df = pd.merge(sdf, pdf, on="sku_id", how="left")
df = pd.merge(df, stdf, on="store_id", how="left")

# Profit
df["Profit"] = df["total_value"] - (df["cost_price"] * df["quantity"])

# Q1: monthly sales trend
monthly_sales = df.groupby(df["date"].dt.to_period("M"))["total_value"].sum()

# Q2: category sales and profit
categories_performance = df.groupby("category").agg(
    total_sales=("total_value", "sum"), total_profit=("Profit", "sum"))

# Ad-hoc: products below reorder point
low_stocks = idf[idf["stock_on_hand"] < idf["reorder_point"]]
```

## 7. Power BI Dashboard
### Data model
Star schema: `Sales` (fact) related to `SKUs`, `Stores` and a `Date` table.

### Key measures (DAX)
```DAX
Total Sale = SUM(Sales[total_value])
Total Quantity = SUM(Sales[quantity])
Total Cost = SUMX(Sales, Sales[quantity] * RELATED(SKUs[cost_price]))
Total Profit = [Total Sale] - [Total Cost]
Profit Margin % = DIVIDE([Total Profit], [Total Sale], 0)
Total Customer = DISTINCTCOUNT(Sales[customer_id])
```

### Dashboard views (bookmarks)
| View | Visuals |
|---|---|
| **Overview** | Monthly sales trend, sales by channel, category sales vs profit, top 10 stores, top profitable subcategories |
| **Profitability** | Profit and margin trend, sales vs profit scatter, margin by category, margin by subcategory, profit summary table |
| **Stores and Cities** | Sales by city over time, city treemap, city sales vs profit, store profit ranking, store performance table |

**Interactivity:** slicers for Year, Category, City and Channel; Bookmark Navigator for the three views; Reset All bookmark button; custom theme and canvas background.

### Screenshots
![Overview](https://github.com/Spidey3332/Blue-Mart-Retail-Analysis/blob/main/Overview.png)
![Profitability](https://github.com/Spidey3332/Blue-Mart-Retail-Analysis/blob/main/profitability.png)
![Stores and Cities](https://github.com/Spidey3332/Blue-Mart-Retail-Analysis/blob/main/Stores%20and%20Cities.png)

## 8. Key Insights
- **Headline KPIs:** $73M total sales, $21.1M profit, 28.82% margin, 1,677K units sold, 5,001 customers.
- **Electronics dominates:** about $41M sales (roughly 56% of revenue) and about $12M profit.
- **Profit drivers:** Batteries, Cables, Chargers and Mobile Accessories are the top profit subcategories.
- **Margin watch:** Chargers earn $2.31M profit but at a 25.04% margin, below the 28.82% average. Personal Care has the lowest category margin (25.86%).
- **Channels:** Store contributes 41.29% of revenue, Website 27.73%, MobileApp 17.89%. Digital channels together make up about 59% of sales.
- **Cities:** Dubai leads (about $41M sales, $12M profit), then Abu Dhabi (about $20M, $6M) and Sharjah (about $12M, $3M).
- **Stores:** Top stores are close in sales, so ranking by profit and margin gives more useful separation.
- **Seasonality:** Sales follow a repeating yearly peak and dip pattern rather than a steady climb.

## 9. Recommendations
1. Protect and grow Electronics accessories, the main profit engine.
2. Review pricing and supplier cost for low-margin items such as Chargers and Personal Care.
3. Invest in digital channels, which already account for most revenue.
4. Plan inventory and promotions around the yearly peaks.
5. Use the reorder-point and stock-out checks to keep fast-selling items in stock.

## 10. Author
** Shivam Sharma ** | Data Analyst
