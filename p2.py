import pandas as pd
import matplotlib.pyplot as plt
import os

# Data dictionary
data = {
    'Date': [
        '2023-02-10', '2023-04-15', '2023-05-28', '2023-07-03', '2023-08-16',
        '2023-09-01', '2023-10-10', '2023-11-05', '2023-12-19', '2024-01-22',
        '2024-02-17', '2024-03-09', '2024-04-14', '2024-05-25', '2024-06-03',
        '2024-07-18', '2024-08-09', '2024-09-15', '2024-10-29', '2024-11-11',
        '2024-12-05', '2025-01-10', '2025-02-28', '2025-03-16', '2025-04-08'
    ],
    'Product': [
        'TechStick', 'NeoCam', 'HyperDrive', 'XPhone', 'AlphaPad',
        'SmartLens', 'ZetaWatch', 'SoundDots', 'TechStick', 'NeoCam',
        'XPhone', 'AlphaPad', 'HyperDrive', 'SmartLens', 'ZetaWatch',
        'NeoCam', 'SoundDots', 'TechStick', 'AlphaPad', 'XPhone',
        'SmartLens', 'NeoCam', 'HyperDrive', 'ZetaWatch', 'SoundDots'
    ],
    'Category': [
        'Gadgets', 'Accessories', 'Electronics', 'Devices', 'Gadgets',
        'Wearables', 'Wearables', 'Accessories', 'Gadgets', 'Devices',
        'Electronics', 'Devices', 'Wearables', 'Accessories', 'Gadgets',
        'Electronics', 'Accessories', 'Gadgets', 'Devices', 'Gadgets',
        'Wearables', 'Electronics', 'Gadgets', 'Wearables', 'Accessories'
    ],
    'Units Sold': [
        58, 27, 42, 90, 33,
        15, 18, 47, 67, 39,
        70, 21, 55, 29, 48,
        62, 35, 51, 44, 88,
        23, 38, 49, 66, 31
    ],
    'Unit Price': [
        899.99, 349.50, 289.99, 699.00, 799.00,
        129.00, 299.99, 159.99, 649.00, 499.99,
        899.99, 599.50, 399.00, 199.99, 349.00,
        749.00, 179.99, 289.50, 629.00, 999.00,
        259.99, 559.50, 309.99, 379.00, 189.99
    ],
    'Region': [
        'South', 'North', 'West', 'East', 'Central',
        'South', 'West', 'East', 'Central', 'North',
        'West', 'East', 'Central', 'South', 'West',
        'North', 'Central', 'East', 'West', 'South',
        'North', 'West', 'East', 'Central', 'South'
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Convert 'Date' to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Calculate Revenue and Month
df['Revenue'] = df['Units Sold'] * df['Unit Price']
df['Month'] = df['Date'].dt.to_period('M')

# Create output directory
output_dir = "sales_analysis_outputs"
os.makedirs(output_dir, exist_ok=True)

# 1. Monthly Revenue Trend
monthly_revenue = df.groupby('Month')['Revenue'].sum()
plt.figure(figsize=(10, 5))
monthly_revenue.plot(kind='line', marker='o')
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.grid(True)
plt.tight_layout()
plt.savefig(f"{output_dir}/monthly_revenue_trend.png")
plt.close()

# 2. Sales by Category
category_sales = df.groupby('Category')['Revenue'].sum()
plt.figure(figsize=(8, 5))
category_sales.plot(kind='bar', color='skyblue')
plt.title('Sales by Product Category')
plt.ylabel('Revenue')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"{output_dir}/sales_by_category.png")
plt.close()

# 3. Top 5 Products by Revenue
product_revenue = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(5)
plt.figure(figsize=(8, 5))
product_revenue.plot(kind='barh', color='green')
plt.title('Top 5 Products by Revenue')
plt.xlabel('Revenue')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(f"{output_dir}/top_5_products.png")
plt.close()

# 4. Regional Sales Distribution
region_sales = df.groupby('Region')['Revenue'].sum()
plt.figure(figsize=(6, 6))
region_sales.plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title('Sales Distribution by Region')
plt.ylabel('')
plt.tight_layout()
plt.savefig(f"{output_dir}/regional_sales_distribution.png")
plt.close()

print("All charts saved successfully!")
