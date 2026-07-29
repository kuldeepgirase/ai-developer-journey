# Product blueprint

class Product:

    # Constructor method
    def __init__(self, name, price, quantity):

        # Attributes of the class
        self.name = name
        self.price = price
        self.quantity = quantity
# Creating an object of the Product class
product1 = Product("PVC Window", 5000, 10)
product2 = Product("Aluminium Window", 7000, 5)
print("Product 1 Name:", product1.name)
print("Product 2 Name:", product2.name)