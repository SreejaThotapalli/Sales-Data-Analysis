import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv('data/sales_data.csv')

# Show first few rows
print("📊 Preview of Sales Data:")
print(data.head())

# Convert Date column to datetime
data['Date'] = pd.to_datetime(data['Date'])

# 1️⃣ Total Revenue
total_sales = data['Total Sales'].sum()
print(f"\n💰 Total Revenue: ₹{total_sales}")

# 2️⃣ Sales by Category
category_sales = data.groupby('Category')['Total Sales'].sum()
print("\n📦 Sales by Category:")
print(category_sales)

# 3️⃣ Top 5 Products
top_products = data.groupby('Product')['Total Sales'].sum().sort_values(ascending=False).head(5)
print("\n🏆 Top 5 Products:")
print(top_products)

# 4️⃣ Monthly Sales Trend
data['Month'] = data['Date'].dt.month
monthly_sales = data.groupby('Month')['Total Sales'].sum()
print("\n📅 Monthly Sales Trend:")
print(monthly_sales)

# 5️⃣ Regional Sales
region_sales = data.groupby('Region')['Total Sales'].sum()
print("\n🌍 Sales by Region:")
print(region_sales)

# Plot monthly trend
plt.figure(figsize=(8,4))
plt.plot(monthly_sales.index, monthly_sales.values, marker='o', color='purple')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales (₹)')
plt.grid(True)
plt.show()
