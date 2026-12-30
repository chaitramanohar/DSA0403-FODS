import pandas as pd

# Create customer data
data = {
    'Customer_ID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Age': [20, 25, 30, 25, 35, 20, 30, 25, 40, 35]
}

# Create DataFrame
df = pd.DataFrame(data)

# Find frequency distribution
frequency = df['Age'].value_counts().sort_index()

# Display output
print("Customer Data:")
print(df)

print("\nFrequency Distribution of Customer Ages:")
print(frequency)
