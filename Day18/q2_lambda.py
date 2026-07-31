# A lambda is an anonymus (unnamed) function.
# It is used when the function is small and needed only for a simple operation.

# Normal Function
def square(number):
    return number ** 2

print(square(5)) # 25

# Same using lambda
# 'square' store the lambda function
# 'number' is the input parameter and 'number ** 2' is automatically returned.

square = lambda number: number ** 2
print(square(3))

add = lambda num1, num2: num1 + num2
print(add(20,30))

multiply = lambda num1, num2: num1 * num2
print(multiply(10,20))


# Product Price

prices = [100, 200, 300, 400]

# Increase every price by 10%
increase_price = lambda price: price * 1.10

print(increase_price(100)) #110.00000000000001
print(f"{increase_price(100):.2f}") # 110.00
print(round(increase_price(200), 2)) # 220.0