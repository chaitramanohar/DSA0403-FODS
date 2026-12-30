import matplotlib.pyplot as plt

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

temperature = [25, 27, 30, 33, 35, 32, 29, 28, 27, 26, 24, 23]

rainfall = [20, 15, 30, 40, 60, 150, 200, 180, 120, 80, 40, 25]

# Line Plot - Temperature
plt.figure()
plt.plot(months, temperature, marker='o')
plt.title("Monthly Temperature")
plt.xlabel("Months")
plt.ylabel("Temperature (°C)")
plt.grid()
plt.show()

# Scatter Plot - Rainfall
plt.figure()
plt.scatter(months, rainfall)
plt.title("Monthly Rainfall")
plt.xlabel("Months")
plt.ylabel("Rainfall (mm)")
plt.grid()
plt.show()
