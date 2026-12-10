import pandas as pd


# Load dataset
df = pd.read_csv("../dataset/sales_data.csv")

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["Unit_Price"]

# 1. Total Revenue
total_revenue = df["Revenue"].sum()
print("Total Revenue:", total_revenue)

# 2. Total Profit
total_profit = df["Profit"].sum()
print("Total Profit:", total_profit)

# 3. Revenue by Product
product_revenue = df.groupby("Product")["Revenue"].sum()
print("\nRevenue by Product:")
print(product_revenue)

# 4. Profit by Region
region_profit = df.groupby("Region")["Profit"].sum()
print("\nProfit by Region:")
print(region_profit)

# 5. Monthly Revenue
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.strftime("%B")

monthly_revenue = df.groupby("Month")["Revenue"].sum()
print("\nMonthly Revenue:")
print(monthly_revenue)
