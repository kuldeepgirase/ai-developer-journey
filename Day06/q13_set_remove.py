#  Remove the specified element from the set.
# Raises an error(KeyError) if the element is not found.
# Syntax: set_name.remove(element)

skills = {"Python", "SQL", "AI", "Java"}
skills.remove("Java")
print(skills)


employees = {"Kuldeep", "Amit", "Bhushan"}
employees.remove("Amit")
print(employees)

skills.remove("AWS")
employees.remove("Nirmal")
print(skills)
print(employees)
