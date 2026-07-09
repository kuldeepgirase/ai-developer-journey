# Product price validation using assert.
product_name = input("Enter Product Name: ")
price = float(input("Enter Product Price: "))
assert price > 0, "Price cannot be zero or negative."
print("Product added successfully.")