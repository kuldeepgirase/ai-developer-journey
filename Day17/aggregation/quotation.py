from product  import Products

class Quotation:

    def __init__(self, products: list[Products]):
        self.products = products

    def display_product(self):
        for product in self.products:
            print(product.name, "-", product.price)