# Import OS module
import os 

# Checks if the file exists before deleting it.
if os.path.exists("employee.txt"): #If the file doesn't exist,Python throws an error.That's why we first use this.

    # Deletes the file.
    os.remove("employee.txt") # Deletes the file permanently.
    print("File deleted successfully.")
else:
    print("File does not exist.")