import numpy as np

# Quarterly sales data
sales_data = np.array([10000, 15000, 18000, 25000])

# Calculate total sales
total_sales = np.sum(sales_data)

# Calculate percentage increase from Q1 to Q4
q1 = sales_data[0]
q4 = sales_data[3]

percentage_increase = ((q4 - q1) / q1) * 100

print("Quarterly Sales:", sales_data)
print("Total Annual Sales:", total_sales)
print("Percentage Increase:", percentage_increase, "%")
