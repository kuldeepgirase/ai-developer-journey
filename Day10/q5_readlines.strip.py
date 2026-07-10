file = open("student.txt", "r")

lines = file.readlines()

for line in lines:
    print(line.strip()) # Prints each line without extra blank lines.

file.close()