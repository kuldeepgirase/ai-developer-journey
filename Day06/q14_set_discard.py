# Remove the specified element if it exixts.
# Does nothing if the element is not found.
# Syntax: set_name.discard(element)

skills = {"Python", "SQL", "AI", "Java"}
#skills.discard("Java")
#print(skills)


employees = {"Kuldeep", "Amit", "Bhushan"}
#employees.discard("Amit")
#print(employees)

skills.discard("AWS")
employees.discard("Nirmal")
print(skills)
print(employees)