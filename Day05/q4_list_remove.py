# Removes the specified element from the list.
# removes only the first occurrence of the specified value.
# Raises an error(ValueError) if the element is not found.

# Syntax:
# list_name.remove(value)

skills = ["Python", "Java", "SQL"]

skills.remove("Java")

print(skills)

employees = ["Kuldeep", "Rahul", "Amit"] #employee leave the company

employees.remove("Rahul")

print(employees)

employees.remove("Bhushan")
print(employees)