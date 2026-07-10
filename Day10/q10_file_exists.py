# Import the os module -> It provides functions to work with files and folders.
# Returns True if the file exists. OR Returns False if the file doesn't exists.
import os

# Checks whether the file exists
if os.path.exists("employee.txt"):
    print("File Exists.")

else:
     print("File does not exist.")