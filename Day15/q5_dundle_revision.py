class product:

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"Product Name: {self.name}, Price: ${self.price:.2f}"

    def __len__(self):
        return len(self.name)

    def __eq__(self, other):
        if isinstance(other, product):
            return self.name == other.name and self.price == other.price
        return False

# Create Product objects
product1 = product("Laptop", 1000)
product2 = product("Laptop", 1000)
print(product1)  # Output: Product Name: Laptop, Price: $1000.00
print(len(product1))  # Output: 6
print(product1 == product2)  # Output: True