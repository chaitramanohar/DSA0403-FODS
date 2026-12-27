import numpy as np

# Fuel efficiency of different car models (in MPG)
fuel_efficiency = np.array([25, 30, 35, 40, 45])

# Calculate average fuel efficiency
average = np.mean(fuel_efficiency)

# Calculate percentage improvement between two car models
old_model = fuel_efficiency[0]
new_model = fuel_efficiency[4]

improvement = ((new_model - old_model) / old_model) * 100

print("Fuel Efficiency:", fuel_efficiency)
print("Average Fuel Efficiency:", average, "MPG")
print("Percentage Improvement:", improvement, "%")
