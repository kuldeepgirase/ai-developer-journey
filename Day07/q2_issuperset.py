# issuperset() checks whether the first set contains all element of the second set.
# Syntax: set1.issuperset(set2)

employee = {
    "Kuldeep",
    "Divya",
    "Jaydeep",
    "Shital",
    "Sagar",
    "Bhushan"
}

developer = {
    "Jaydeep",
    "Kuldeep",
    "Bhushan",
}

# verify whether all developers belong to the Employees group.

print(employee.issuperset(developer))