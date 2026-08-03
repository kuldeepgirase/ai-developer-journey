# compare the string using map() and list comprehension
# using map() function
def compare_strings(str1, str2):
    return str1.lower() == str2.lower()

strings1 = ["Hello", "World", "Python"]
strings2 = ["hello", "world", "Java"]

# Compare strings using map() function
comparison_results = list(map(compare_strings, strings1, strings2))
print("Comparison results using map():", comparison_results)

# using list comprehension
comparison_results_lc = [str1.lower() == str2.lower() for str1, str2 in zip(strings1, strings2)]
print("Comparison results using list comprehension:", comparison_results_lc)

# using lambda function with map()
comparison_results_lambda = list(map(lambda str1, str2: str1.lower() == str2.lower(), strings1, strings2))
print("Comparison results using lambda with map():", comparison_results_lambda)

# Q1. Why do we use map()?
# map() is used when we want to perform the same operation on every element of a collection.
# Q2. What is the difference between a normal function and a lambda function?
# A normal function is reusable and suitable for complex logic. 
# A lambda function is an anonymous function used for short, simple, one-time operations.
# Q3. Why do we pass a function reference instead of calling the function?
# We pass the function reference because map() is responsible for calling the function for each element of the iterable. 
# If we call the function immediately using (), it executes before map() receives it.