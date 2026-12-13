import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Import cleaned Excel dataset
df = pd.read_excel(
    "C:\\Users\\Shree\\Downloads\\cleaned_ecommerce_dataset.xlsx"
)

print(df.head())
print(df.shape)

# --------------------------------
# 1. BAR CHART - Revenue by Category
# --------------------------------

# Calculate category-wise sales
category_sales = df.groupby("Category")["Total Amount"].sum()

plt.figure(figsize=(10, 5))

category_sales.plot(
    kind="bar",
    title="Revenue by Category"
)

plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("revenue_by_category.png")
plt.show()


# --------------------------------
# 2. LINE CHART - Monthly Sales Trend
# --------------------------------

# Convert Order Date into datetime format
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Extract month and calculate monthly sales
monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Total Amount"].sum()

# Convert month labels into strings
monthly_sales.index = monthly_sales.index.astype(str)

plt.figure(figsize=(10, 5))

monthly_sales.plot(
    kind="line",
    marker="o",
    title="Monthly Sales Trend"
)

plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("monthly_sales_trend.png")
plt.show()


# --------------------------------
# 3. PIE CHART - Payment Mode Distribution
# --------------------------------

payment_data = df["Payment Mode"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    payment_data,
    labels=payment_data.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Payment Mode Distribution")
plt.tight_layout()

plt.savefig("payment_mode_distribution.png")
plt.show()


# --------------------------------
# 4. COMPLETED
# --------------------------------

print("All charts generated successfully!")

