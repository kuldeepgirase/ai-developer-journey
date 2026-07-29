# Product blueprint

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.__price = price
        self.quantity = quantity    
    
    # Getter method for price
    def get_price(self):
        return self.__price
    
    # Setter method for price
    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Price must be positive.")

# Objects of the Product class
product1 = Product("PVC Window", 5000, 10)
print("Product 1 Price:", product1.get_price())

product1.set_price(6000)
print("Updated Product 1 Price:", product1.get_price())