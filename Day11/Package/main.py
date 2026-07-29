# Import the calculator module so its functions can be used
from .calculator import add, subtract, multiply, divide

# Takes input from user.
num1 = float(input("Enter First Number: "))
num2 = float(input("Enter Second Number: "))

# Calls the add() function from the calculator module.
result = add(num1, num2)

# Displays the final result.
print(f"Addition = {result}")

result = subtract(num1, num2)
print(f"Subtraction = {result}")

result = multiply(num1, num2)
print(f"Multiplication = {result}")     

result = divide(num1, num2)
print(f"Division = {result}")


