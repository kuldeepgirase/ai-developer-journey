class Product:

    def __init__(self, price):
        self.price = price

    def __gt__(self, other):
        return self.price > other.price

p1 = Product(3000)
p2 = Product(5000)

print(p1 > p2) #False
print(p2 > p1) #True
print(p2 < p1)