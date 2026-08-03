# Normal Function
# Use a normal function when the logic is complex or the function needs to be reused. 
# Use a lambda function for short, simple, one-time operations.
# This function doubles the given number

def double(number):
    return number * 2

numbers = [1, 2, 3, 4, 5, 6]

# Applys the 'double' function to every element.

result = list(map(double, numbers))

print(result)


# Normal function for calculate cube
def cube(number):
    return number ** 3


# Cube using Map

numbers = [1, 2, 3, 4, 5, 6]

result = list(map(cube, numbers))

print(result)

# same using lambda

numbers = [1, 2, 3, 4, 5, 6]
result = list(map(lambda x: x ** 2, numbers))

print(result)