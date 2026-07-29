# __len__ method is used to define the length of an object.
# It is called when the built-in len() function is used on an object.

class Product:
    def __init__(self, name, price):
        # Store the name and price of the product
        self.name = name
        self.price = price

    # Return the length of the Product object
    def __len__(self):
        # Return the length of the product name
        return len(self.name)

# Create a Product object
product1 = Product("Laptop", 1000) 

# Print the length of the Product object
print(len(product1))
