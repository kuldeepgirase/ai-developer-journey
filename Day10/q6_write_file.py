# "w" Write (creates new or overwrites existing and delete old content first)

# Opens the file in write mode.
file = open("student.txt", "w")

# Writes new content into the file
file.write("Kuldeep Girase\n")
file.write("Infosys\n")
file.write("Python Learning\n")
file.write("AI Engineer\n")

# closes the file
file.close()

print("Data written successfully")


