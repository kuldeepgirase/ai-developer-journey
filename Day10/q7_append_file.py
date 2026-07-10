# "a" = Append Mode
# Keeps the old data || Adds new data at the end of the file. || Creates the files if it doesn't exist.

# Opens the file in append mode.
file = open("student.txt", "a")

# Adds the new data at the end of the file.
file.write("Google Workspace Admin\n") # Adds data without deleting existing data.
file.write("Learning AI with Python\n")

# Closes the file.
file.close()

print("Data appended successfully.")
