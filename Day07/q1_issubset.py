# Checks whether all elements of first set are present in the second set.
# Returns: True ot False
# Syntax: set1.issubset(set2)

hr = {
    "Amit",
    "Shital"
}

employee = {
    "Kuldeep",
    "Bhushan",
    "Divya",
    "Amit",
    "Shital"
}
 # Verify whether all HR members are employees.

print(hr.issubset(employee))