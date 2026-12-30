
import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as stats

# Sample data of 18 adults
data = {
    'Age': [23, 25, 28, 30, 32, 35, 38, 40, 42,
            45, 47, 50, 52, 55, 57, 60, 62, 65],

    'Fat': [12, 15, 18, 20, 22, 25, 27, 29, 30,
            32, 34, 36, 38, 40, 42, 44, 46, 48]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display data
print("Adult Data:")
print(df)

# Calculate statistics
print("\nMean:")
print(df.mean())

print("\nMedian:")
print(df.median())

print("\nStandard Deviation:")
print(df.std())

# Boxplots
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.boxplot(df['Age'])
plt.title("Boxplot of Age")
plt.ylabel("Age")

plt.subplot(1, 2, 2)
plt.boxplot(df['Fat'])
plt.title("Boxplot of Body Fat")
plt.ylabel("Fat Percentage")

plt.tight_layout()
plt.show()

# Scatter plot
plt.scatter(df['Age'], df['Fat'])
plt.xlabel("Age")
plt.ylabel("Body Fat Percentage")
plt.title("Age vs Body Fat")
plt.show()

# Q-Q plots
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
stats.probplot(df['Age'], dist="norm", plot=plt)
plt.title("Q-Q Plot of Age")

plt.subplot(1, 2, 2)
stats.probplot(df['Fat'], dist="norm", plot=plt)
plt.title("Q-Q Plot of Body Fat")

plt.tight_layout()
plt.show()
