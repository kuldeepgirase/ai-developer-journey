# Custom exception for age validation.
class AgeNotEligibleError(Exception):
    pass
    
try: 
    # Takes age as input from the user.
    age = int(input("Enter Age: "))
    
    # Raises custom exception if age is below 18.
    if age < 18:
        raise AgeNotEligibleError("Age is below 18")
except AgeNotEligibleError as e:
    # Executes when the custom exception is raised.
    print(e)

else:
    # Executes only if no exception occurs.
    print("Access Granted")
