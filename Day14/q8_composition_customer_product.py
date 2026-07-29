class Customer:
    def __init__(self, name):
        self.name = name
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
class Qoutation:
    def __init__(self, customer, product):
        self.customer = customer
        self.product = product

    def display(self):
        print("Customer Name:", self.customer.name)
        print("Product Name:", self.product.name)
        print("Product Price:", self.product.price)

# Create a Customer object
customer1 = Customer("Kuldeep")
# Create a Product object
product1 = Product("Laptop", 1000)          
# Create a Qoutation object and associate it with the Customer and Product objects
quotation1 = Qoutation(customer1, product1) 
quotation1.display()