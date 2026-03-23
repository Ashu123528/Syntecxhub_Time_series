import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ===============================
# CREATE DATA FOLDER
# ===============================
if not os.path.exists("data"):
    os.makedirs("data")

# ===============================
# LOAD DATA
# ===============================
df = pd.read_excel("superstore_sales.xlsx")

# Convert date column
df["order_date"] = pd.to_datetime(df["order_date"])

# ===============================
# BASIC DATA INFO
# ===============================
print("Shape:", df.shape)
print("\nColumns:\n", df.columns)
print("\nMissing Values:\n", df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())
print("\nTotal Sales:", df["sales"].sum())

# ===============================
# TIME SERIES ANALYSIS
# ===============================
# Monthly Sales
df["month"] = df["order_date"].dt.to_period("M")
monthly_sales = df.groupby("month")["sales"].sum()

plt.figure()
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("data/monthly_sales.png")
plt.close()

# Quarterly Sales
df["quarter"] = df["order_date"].dt.to_period("Q")
quarterly_sales = df.groupby("quarter")["sales"].sum()

plt.figure()
quarterly_sales.plot()
plt.title("Quarterly Sales Trend")
plt.xlabel("Quarter")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("data/quarterly_sales.png")
plt.close()

# ===============================
# CATEGORY / REGION BAR CHARTS
# ===============================
region_sales = df.groupby("region")["sales"].sum()

plt.figure()
region_sales.plot(kind="bar")
plt.title("Region wise Sales")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("data/region_sales_bar.png")
plt.close()

category_sales = df.groupby("category")["sales"].sum()

plt.figure()
category_sales.plot(kind="bar")
plt.title("Category wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("data/category_sales_bar.png")
plt.close()

# ===============================
# PIE CHART
# ===============================
plt.figure()
category_sales.plot(kind="pie", autopct='%1.1f%%')
plt.title("Sales Share by Category")
plt.ylabel("")
plt.tight_layout()
plt.savefig("data/category_sales_pie.png")
plt.close()

# ===============================
# TOP PRODUCTS
# ===============================
top_products = df.groupby("product_name")["sales"].sum().sort_values(ascending=False).head(5)

plt.figure()
top_products.plot(kind="bar")
plt.title("Top 5 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("data/top_products.png")
plt.close()

# ===============================
# SUMMARY REPORT
# ===============================
summary = f"""
Superstore Sales Analysis Summary
---------------------------------
Total Sales: {df['sales'].sum()}

Top Region by Sales:
{region_sales.idxmax()}

Top Category by Sales:
{category_sales.idxmax()}

Top Product:
{top_products.idxmax()}

Monthly Sales Observations:
Sales fluctuate across months showing seasonal trends.

Quarterly Sales Observations:
Quarterly aggregation smooths monthly fluctuations and shows overall growth trend.
"""

with open("data/summary.txt", "w") as f:
    f.write(summary)

print("\nAnalysis Completed. All charts saved in data folder.")