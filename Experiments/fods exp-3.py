import numpy as np

# Create house data (Bedrooms, Square Footage, Sale Price)
house_data = np.array([[3, 1200, 250000],
                       [5, 1800, 400000],
                       [4, 1500, 300000],
                       [6, 2200, 500000],
                       [5, 2000, 450000]])

# Filter houses with more than 4 bedrooms
filtered_data = house_data[house_data[:, 0] > 4]

# Calculate average sale price
average_price = np.mean(filtered_data[:, 2])

print("Houses with more than 4 bedrooms:")
print(filtered_data)

print("Average Sale Price:", average_price)
