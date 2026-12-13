import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel("C:\\Users\\Shree\\Downloads\\ecommerce_dataset.xlsx")

print(df.head())
print(df.shape)
print(df.info())
print(df.describe())
print(df.isnull().sum())

df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)

df["Category"] = df["Category"].fillna("Unknown")

print(df.duplicated().sum())

df = df.drop_duplicates()

df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

df = df[df["Quantity"] >= 0]
df = df[df["Unit Price"] > 0]

# Save cleaned data into a separate Excel file

output_path = r"C:\Users\Shree\Downloads\cleaned_ecommerce_dataset.xlsx"

df.to_excel(output_path, index=False)

print("Data cleaning completed successfully!")
print("Cleaned Excel file saved at:", output_path)




