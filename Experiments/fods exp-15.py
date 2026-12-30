import pandas as pd

# Create post data
data = {
    'Post_ID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Likes': [100, 200, 150, 100, 250, 200, 100, 300, 150, 200]
}

# Create DataFrame
df = pd.DataFrame(data)

# Calculate frequency distribution
frequency = df['Likes'].value_counts().sort_index()

# Display output
print("Social Media Post Data:")
print(df)

print("\nFrequency Distribution of Likes:")
print(frequency)
