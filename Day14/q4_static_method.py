class Product:
    count = 0

    @staticmethod # Indicates that the method is a static method.
    #Independent utility function that does not depend on the instance or class variables
    def is_valid_price(price):
        if price > 0:
            return True
        else:
            return False    

# Call the static method to check if a price is valid
print(Product.is_valid_price(100))  # Output: True
print(Product.is_valid_price(-50))  # Output: False