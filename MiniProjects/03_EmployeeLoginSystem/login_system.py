# Custom exception for age validation.
class AgeNotEligibleError(Exception):
    pass
try:    
    employee_id = int(input("Enter Employee ID: ")) 
    age = int(input("Enter Employee's Age: ")) 
    if age < 18:
        raise AgeNotEligibleError("Age is below 18")
except AgeNotEligibleError as e:
    # Executes when the custom exception is raised.
    print(e)
except ValueError:
    print("Invalid Input. Please enter numbers only.")
else: 
    print("Access Granted")

finally:
    # This block always execues.
    print("Thank you for visiting")

