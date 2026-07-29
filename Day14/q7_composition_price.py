class Product:

    def __init__(self, name, price):
        self.name = name
        self.price = price

class Qoutation:

    def __init__(self, product):
        self.product = product

    def display(self):
        print("Product Name:", self.product.name)
        print("Product Price:", self.product.price)

# Create a Product object
product1 = Product("Laptop", 1000)

# Create a Qoutation object and associate it with the Product object
quotation1 = Qoutation(product1)

# Display the details of the associated Product object
quotation1.display()