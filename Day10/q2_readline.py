# Opens the file in read mode
file = open("student.txt", "r")

# Reads only first line.
line = file.readline()

# Displaying the first line.
print(line)

# Close the file.
file.close()