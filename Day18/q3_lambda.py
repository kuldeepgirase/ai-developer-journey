# Product list (Each is stored as tuple)
products = [
    ("PVC Window", 15000),
    ("Sliding Door", 6000),
    ("Glass Partition", 17000),
    ("Aluminium", 12000)
]

# Sort products based on price (first value in tuple)
products.sort(key=lambda product: product[0])
print(products)

# Sort products based on price (second value in tuple)
products.sort(key=lambda product: product[1])
print(products)