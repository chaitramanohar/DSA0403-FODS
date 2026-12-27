# Item prices and quantities
prices = [100, 200, 300]
quantities = [2, 1, 3]

# Discount and tax rates
discount_rate = 10
tax_rate = 5

# Calculate total price
total = sum(prices[i] * quantities[i] for i in range(len(prices)))

# Calculate discount
discount = total * discount_rate / 100

# Calculate price after discount
discounted_price = total - discount

# Calculate tax
tax = discounted_price * tax_rate / 100

# Calculate final cost
final_cost = discounted_price + tax

print("Total Price:", total)
print("Discount:", discount)
print("Price After Discount:", discounted_price)
print("Tax:", tax)
print("Final Cost:", final_cost)
