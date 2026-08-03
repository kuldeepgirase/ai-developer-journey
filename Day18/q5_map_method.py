# Function → What work should be done?
# Iterable → On which collection should the work be done?
# map() → Takes each element from the iterable, calls the function, and returns a map object.

# without map add 18% gst in price
# Product prices
prices = [10000, 29000, 30000 ,5000]

# Empty list to store new prices
new_prices = []

# Loop through every prices
for price in prices:

    # Add 18% GST and store it in new list
    new_prices.append(price* 1.18)

# Print updated price
print(new_prices)

# Same solution using map()

prices = [28000, 12000, 32000, 40000]

# Apply GST to every price using map()
new_prices = map(lambda price: price * 1.18, prices)

# convert map object into list
new_prices = list(new_prices)

# Print updated prices
print(new_prices)