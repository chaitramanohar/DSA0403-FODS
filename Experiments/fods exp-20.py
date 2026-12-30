
import numpy as np
from scipy import stats

# Sample conversion rate data
A = np.array([
    12, 15, 14, 13, 16, 12, 14, 15, 13, 16
])

B = np.array([
    18, 17, 16, 19, 15, 18, 17, 16, 20, 18
])

# Calculate mean
mean_A = np.mean(A)
mean_B = np.mean(B)

print("Mean Conversion Rate of A:", mean_A)
print("Mean Conversion Rate of B:", mean_B)

# Perform independent t-test
t_stat, p_value = stats.ttest_ind(A, B)

print("\nT-statistic:", t_stat)
print("P-value:", p_value)

# Check statistical significance
if p_value < 0.05:
    print("There is a statistically significant difference.")
else:
    print("There is no statistically significant difference.")
