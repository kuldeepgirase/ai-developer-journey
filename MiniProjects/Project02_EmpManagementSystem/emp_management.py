# Task 1: Create 3 employee dictionaries.

employee1 = {
    "name": "Kuldeep",
    "department": "MSWT",
    "role": "GWS Admin",
    "experience": 4,
    "license": "Enterprise Plus",
    "status": "Active"
}

employee2 = {
    "name": "Bhushan",
    "department": "MSWT",
    "role": "Junior GWS Admin",
    "experience": 2,
    "license": "Enterprise Plus",
    "status": "Active"
}

employee3 = {
    "name": "Shital",
    "department": "MSWT",
    "role": "GWS Trainee",
    "experience": 1,
    "license": "Enterprise Plus",
    "status": "Active"
}

# Task 2: Print complete employee details.
print(f"Employee 1 Details: {employee1}")
print(f"Employee 2 Details: {employee2}")
print(f"Employee 3 Details: {employee3}")

# Task 3: Print only Name/Role/License
emp1_name = employee1.get("name")
emp1_role = employee1.get("role")
emp1_license = employee1.get("license")

print(f"Employee 1 Name, Role, license: {emp1_name}, {emp1_role}, {emp1_license}")

emp2_name = employee2.get("name")
emp2_role = employee2.get("role")
emp2_license = employee2.get("license")

print(f"Employee 2 Name, Role, license: {emp2_name}, {emp2_role}, {emp2_license}")

emp3_name = employee3.get("name")
emp3_role = employee3.get("role")
emp3_license = employee3.get("license")

print(f"Employee 3 Name, Role, license: {emp3_name}, {emp3_role}, {emp3_license}")

# Task 4: Promote Kuldeep from GWS Admin to Senior GWS Admin.
employee1.update({
    "role" : "Senior GWS Admin"
})

# Task 5: Manager says "Add employee loaction".
employee1["location"] = "Pune"
employee2["location"] = "Mumbai"
employee3["location"] = "Nagpur"

# Task 6: Backup employee1 before making any changes.
emp1_backup = employee1.copy()

# Task 7: Remove location field from all employee
employee1.pop("location")
employee2.pop("location")
employee3.pop("location")

# Task 8: Generate Employee Report.

print("=============================")
print("      Employee Report        ")
print("=============================")

print(f"Employee Name: {employee1['name']}")
print(f"Role: {employee1['role']}")
print(f"Department: {employee1['department']}")
print(f"License: {employee1['license']}")
print(f"Status: {employee1['status']}")
print(f"Experience: {employee1['experience']}")