# __str__ method is used to define a string representation of an object. 
# It is called when the object is printed or converted to a string.
# Python automatically calls the __str__ method when you use the print(object) function on an object.

class Product:
    def __init__(self, name, price):

        # Store the name and price of the product
        self.name = name
        self.price = price

    # Return a string representation of the Product object
    def __str__(self):

        # Always return a string.
        # Never use print() inside the __str__ method, as it is meant to return a string, not print it.
        return f"Product Name: {self.name}, Price: ${self.price:.2f}"

# Create a Product object
product1 = Product("Laptop", 1000)

# Print the string representation of the Product object
print(product1)
