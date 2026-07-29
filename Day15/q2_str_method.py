class Customer:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Customer Name: {self.name}, Age: {self.age}"

# Create a Customer object
customer1 = Customer("Kuldeep", 30)
# Print the string representation of the Customer object
print(customer1)
customer2 = Customer("John", 25)
print(customer2)