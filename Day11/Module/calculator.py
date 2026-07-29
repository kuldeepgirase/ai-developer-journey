# This function adds two numbers and returns the reult.

# Displays the current value of the special __name__ variable.
print(f"calculator.py __name-- = {__name__}")

def add(a, b):
    return a + b

# This function adds two numbers and returns the reult.
def subtract(a, b):
    return a - b

# This function multiply two numbers and returns the reult.
def multiply(a, b):
    return a * b

# This function divide two numbers and returns the reult.
def divide(a, b):
    return a - b


# Executes only when this fle is run directly.
if __name__ == "__main__":
    print("Calculator is running from calculator.py")
    print(add(10, 20))