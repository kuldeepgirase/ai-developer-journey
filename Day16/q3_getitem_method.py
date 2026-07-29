class Product:

    def __init__(self, products):
        self.products = products

    def __getitem__(self, index):
        return self.products[index]

p = Product(["PVC Window", "Door", "Glass Window"])

print(p[1])
print(p[0])
print(p[2])