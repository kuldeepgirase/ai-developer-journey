# TypeError -> write() argument must be string, not list.
# Because write() accepts only one string.
# writeline(lines) -> writes every string from the list into the file.

lines = [
    "Hello\n",
    "Kuldeep\n",
    "Python\n"
]

with open("student.txt", "w") as file:
    file.writelines(lines)