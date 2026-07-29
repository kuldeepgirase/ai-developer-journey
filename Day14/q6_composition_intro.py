class Customer:
    def __init__(self, name):
        self.name = name

class Qoutation:
    def __init__(self, customer):
        self.customer = customer

# Create a Customer object
customer1 = Customer("Kuldeep")

# Create a Qoutation object and associate it with the Customer object
quotation1 = Qoutation(customer1)

# Accessing the name of the associated Customer object
print("Customer Name:", quotation1.customer.name)  

     

    