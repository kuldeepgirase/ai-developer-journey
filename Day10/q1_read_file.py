
# "w" Write (creates new or overwrites existing and delete old content first)
# "a" Append (adds data at the end)
# "x" Create bew file(error if the file exists)

# open() -> Opens the door.
# file -> Person standing inside the room.
# read() -> Person reads the book.
# close() -> Person close the door

# Open the file in read mode
file = open("student.txt", "r") # "r" read file

# Reads the entire file.
data = file.read()

# Display the file content.
print(data)

# Closes the file.
file.close()