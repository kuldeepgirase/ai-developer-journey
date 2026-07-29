# __eq__ method is used to define the equality comparison of an object.
# It is called when the == operator is used to compare two objects.

class Product:
    def __init__(self, name, price):
        # Store the name and price of the product
        self.name = name
        self.price = price

    # Define the equality comparison for the Product object
    # other -- the other object to compare with
    def __eq__(self, other):

        # Check if the other object is also a Product
        # isinstance() function is used to check if the other object is an instance of the Product class
        if isinstance(other, Product):
            # Compare the names and prices of the two products
            return self.name == other.name and self.price == other.price
        # If the other object is not a Product, return False
        return False

# Create two Product objects
product1 = Product("Laptop", 1000)
product2 = Product("Laptop", 1000)
product3 = Product("Desktop", 1500)

# Compare the products for equality
print(product1 == product2)  # True
print(product1 == product3)  # False