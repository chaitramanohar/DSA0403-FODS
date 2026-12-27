import pandas as pd

# Create sales data
sales_data = pd.DataFrame({
    'Product_Name': ['Laptop', 'Mobile', 'Laptop', 'Tablet',
                     'Mobile', 'Headphones', 'Tablet', 'Mobile'],
    'Quantity_Sold': [10, 25, 15, 20, 30, 12, 15, 20]
})

# Calculate total quantity sold for each product
product_sales = sales_data.groupby('Product_Name')['Quantity_Sold'].sum()

# Sort products in descending order and find top 5
top_5 = product_sales.sort_values(ascending=False).head(5)

# Display results
print("Top 5 Best-Selling Products:")
print(top_5)
