employees = [
    ("Kuldeep", 40450),
    ("Bhushan", 40000),
    ("Sagar", 25000),
    ("Jaydeep", 145000)
]
# Sort employee by salary in ascending order
employees.sort(key= lambda employee: employee[1])
print(employees)

# Sort employee by salary in ascending order
employees.sort(key= lambda employee: employee[1], reverse= True)
print(employees)