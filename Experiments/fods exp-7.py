import pandas as pd

# Create order data
order_data = pd.DataFrame({
    'Customer_ID': [101, 102, 101, 103, 102, 101],
    'Order_Date': ['2026-01-10', '2026-01-12', '2026-01-15',
                   '2026-01-18', '2026-01-20', '2026-01-25'],
    'Product_Name': ['Laptop', 'Mobile', 'Laptop',
                     'Tablet', 'Mobile', 'Tablet'],
    'Order_Quantity': [2, 3, 1, 4, 2, 5]
})

# Convert order date into datetime format
order_data['Order_Date'] = pd.to_datetime(order_data['Order_Date'])

# 1. Total number of orders by each customer
customer_orders = order_data.groupby('Customer_ID').size()

# 2. Average order quantity for each product
product_average = order_data.groupby('Product_Name')['Order_Quantity'].mean()

# 3. Earliest and latest order dates
earliest_date = order_data['Order_Date'].min()
latest_date = order_data['Order_Date'].max()

# Display results
print("Total Orders by Each Customer:")
print(customer_orders)

print("\nAverage Order Quantity for Each Product:")
print(product_average)

print("\nEarliest Order Date:", earliest_date)
print("Latest Order Date:", latest_date)
