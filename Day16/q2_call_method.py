class Product:

    def __init__(self, name):
        self.name = name

    def __call__(self):
        print(f"Product Name: {self.name}")

p1 = Product("PVC Window")
p1()
