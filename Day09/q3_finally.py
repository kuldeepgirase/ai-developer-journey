# Finally always executes, whether an exception occurs or not.
# It is commonly used for: 
# Closing database connections
# closing files.
# Closing network connections 
# Releasing resources.

try: 
    amount = int(input("Enter Amount: "))
    print(amount)

except ValueError:
    #Executes if the user enters non-numerical input.
    print("Invalid Amount")

finally:
    # This block always execues.
    print("Thank you for visiting our ATM")