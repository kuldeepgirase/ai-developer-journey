# Opens the file in write mode.
# If the file does not exist, Pyhton creates it.

with open("employee.txt", "w") as file:
    
    # Writes data into the new files.
    file.write("Employee ID : 101\n")
    file.write("Employee Name : Kuldeep Girase\n")
    file.write("Department : AI\n")

print("File Created Successfully.")