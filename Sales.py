import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel("C:\\Users\\Shree\\Downloads\\cleaned_ecommerce_dataset.xlsx")
print(df)

# KPI Analysis

# Total Revenue

# Total Revenue
total_revenue = df["Total Amount"].sum()

# Total Orders
total_orders = df["Order ID"].nunique()

# Average Order Value
average_order_value = total_revenue / total_orders

# Total Units Sold
total_units = df["Quantity"].sum()

# Top Selling Category
top_category = (
    df.groupby("Category")["Total Amount"]
    .sum().idxmax()
)

# Best Revenue Generating Product
best_product = (
    df.groupby("Product Name")["Total Amount"]
    .sum().idxmax()
)

print("Total Revenue:", total_revenue)
print("Total Orders:", total_orders)
print("Average Order Value:", average_order_value)
print("Total Units Sold:", total_units)
print("Top Category:", top_category)
print("Best Product:", best_product)

# Monthly sales analysis

df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Month"] = df["Order Date"].dt.month_name()

monthly_sales = df.groupby("Month")["Total Amount"].sum()

print(monthly_sales)

# Category-wise sales

category_sales = df.groupby(
    "Category"
)["Total Amount"].sum()

print(category_sales)

# Customer analysis

customer_orders = df.groupby(
    "Customer ID"
)["Order ID"].nunique()

print(customer_orders.sort_values(ascending=False))







import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel("C:\\Users\\Shree\\Downloads\\cleaned_ecommerce_dataset.xlsx")
print(df)

# 1. Category-wise revenue
print(df.groupby("Category")["Total Amount"].sum()
      .sort_values(ascending=False))

# 2. Top 5 products
print(df.groupby("Product Name")["Total Amount"].sum()
      .sort_values(ascending=False).head(5))

# 3. Location-wise revenue
print(df.groupby("City")["Total Amount"].sum()
      .sort_values(ascending=False))

# 4. Customer purchase frequency
print(df.groupby("Customer ID")["Order ID"].nunique()
      .sort_values(ascending=False).head(10))

# 5. Payment method distribution
print(df["Payment Mode"].value_counts())

# 6. Average Order Value
total_revenue = df["Total Amount"].sum()
total_orders = df["Order ID"].nunique()

print("Average Order Value:", total_revenue / total_orders)


# Top-Performing Product Category

# Category-wise revenue analysis helps identify the most profitable product category. The company can focus on maintaining product availability and improving marketing strategies for high-performing categories.
# Electronics has generated most profit which is 3399207

# Best-Selling Products

# Product-wise analysis helps identify products that generate the highest revenue or have the highest sales quantity. These products can be prioritized in inventory planning and promotional campaigns.
# Product Name
# Smart Watch      1231698
# Air Fryer         974522
# Running Shoes     646241
# Mixer Grinder     610375
# Denim Jeans       526247

# Sales Contribution by Location

# Location-wise sales analysis helps identify cities or regions that contribute significantly to total revenue. This information can help businesses identify strong markets and potential areas for expansion.
# City
# Chennai                      1610248
# Bengaluru                    1284039
# Mumbai                       1229208
# Pune                         1211665
# Delhi                        1086372
# Hyderabad                     720409
# Kolkata                       708969
# Ahmedabad                     428946
# Nagpur                        349735
# Jaipur                        300514
# Nashik                        298528
# Lucknow                       275809
# Indore                        268699
# Chhatrapati Sambhajinagar     204265
# Kolhapur                      202032

# Customer Purchasing Behaviour

# Customer analysis helps identify frequent customers and understand their purchasing patterns. Businesses can use this information to improve customer engagement and encourage repeat purchases.
# Customer ID
# CUST0368    413
# CUST1514    124
# CUST0086     65
# CUST0770     45
# CUST0029     42
# CUST0128     41
# CUST0605     39
# CUST0387     30
# CUST1720     27
# CUST1589     25

# Payment Method Analysis

# Payment method analysis helps understand customer payment preferences, such as UPI, credit cards, debit cards and cash on delivery. This information can help businesses improve the payment experience.
# Payment Mode
# UPI     2669
# Card    1311
# Cash    1020

# Average Order Value (AOV)

# Average Order Value indicates how much customers spend per order on average. Monitoring AOV helps businesses understand customer spending patterns and evaluate opportunities to increase order value.
# Average Order Value: 2035.8876