# Import the calculator module so its functions can be used
import Day11.Module.calculator as calculator

# Takes input from user.
num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))

# Calls the add() function from the calculator module.
result = calculator.add(num1, num2)

# Displays the final result.
print(f"Addition = {result}")

# Displays the current value of the special __name__ variable.
print(f"main.py __name-- = {__name__}")