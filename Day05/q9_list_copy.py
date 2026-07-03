# Creates a copy of the list.

# Syntax:
# new_list = list_name.copy()

employees = ["Kuldeep", "Rahul", "Amit"]

backup = employees.copy()

backup.append("Zoya")

print("Original:", employees)
print("Backup:", backup)

# without copy
a = ["Python", "Java"]

b = a

b.append("SQL")

print(a)
print("Without Copy:", b)

# with copy

c = ["Python", "Java"]

d = c.copy()

d.append("SQL")

print("Original:", c)
print("Backup:", b)