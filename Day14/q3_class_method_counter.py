class Product:

    # Class variable
    total_products = 0

    def __init__(self, name):

        self.name = name
        Product.total_products += 1  # Increment the class variable for each new product

    @classmethod
    def get_total_products(cls):
        print("Total products:", cls.total_products)

# Create instances of the Product class
product1 = Product("PVC Window")
product2 = Product("Aluminum Door") 
product3 = Product("Glass Panel")

Product.get_total_products()  # Call the class method to display the total number of products