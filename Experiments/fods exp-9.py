import pandas as pd

# Create property data
property_data = pd.DataFrame({
    'Property_ID': [101, 102, 103, 104, 105],
    'Location': ['Chennai', 'Bangalore', 'Chennai', 'Hyderabad', 'Bangalore'],
    'Bedrooms': [3, 5, 4, 6, 5],
    'Area': [1200, 1800, 1500, 2200, 2000],
    'Listing_Price': [5000000, 8000000, 6000000, 9000000, 8500000]
})

# 1. Average listing price in each location
average_price = property_data.groupby('Location')['Listing_Price'].mean()

# 2. Number of properties with more than 4 bedrooms
bedroom_count = (property_data['Bedrooms'] > 4).sum()

# 3. Property with the largest area
largest_property = property_data.loc[property_data['Area'].idxmax()]

# Display results
print("Average Listing Price by Location:")
print(average_price)

print("\nProperties with More Than 4 Bedrooms:", bedroom_count)

print("\nProperty with Largest Area:")
print(largest_property)
