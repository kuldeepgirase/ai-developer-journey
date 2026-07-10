# Opens the file using the 'with' statement.
# Python automatically closes the file after this block

with open("student.txt", "r") as file:
    # Reads the entire file
    data = file.read()

    # Displaying the file 
    print(data)

print("File Closed Automatically")