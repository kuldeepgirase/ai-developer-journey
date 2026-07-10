file = open("student.txt", "r")

# Reads all lines into a list.
lines = file.readlines()

# Prints each line one by one.
for line in lines:
    print(line) # Kuldeep\n .... automatically adds a newline at the end

# Close the file
file.close()