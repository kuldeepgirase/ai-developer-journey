# try -> Executes code that may generate an exception
# except -> Handle the xception if it occurs.
# else -> Executes only if no exception occurs.
# finally -> Executes every time.

try:
    # accept employee id
    employee_id = int(input("Enter Employee ID: "))

except ValueError:
    # Execute if the user enters invalid input.
    print("Invalid Employee ID.")

else: 
    # Executes only when there is no exception.
    print(f"Welcome employee {employee_id}")

finally:
    # Always executes
    print("Login process completed.")
