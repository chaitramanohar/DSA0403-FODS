import numpy as np

# Create a 3x3 matrix representing product sales
sales = np.array([[100, 200, 300],
                  [150, 250, 350],
                  [120, 220, 320]])

# Calculate the average price
average = np.mean(sales)

print("Sales Data:")
print(sales)

print("Average Price:", average)
