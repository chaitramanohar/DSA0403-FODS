import pandas as pd
import string

# Create customer reviews dataset
data = {
    'Review': [
        'Product is very good',
        'Good product and good quality',
        'Product is useful',
        'Very good quality'
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Combine all reviews
text = ' '.join(df['Review']).lower()

# Remove punctuation
for p in string.punctuation:
    text = text.replace(p, '')

# Split text into words
words = text.split()

# Calculate word frequency
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

# Display output
print("Customer Reviews:")
print(df)

print("\nFrequency Distribution of Words:")
for word, count in frequency.items():
    print(word, ":", count)
