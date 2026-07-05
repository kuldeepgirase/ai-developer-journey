# The update() metod is used to: add new key-value pairs or update the value of an existing key.
# Syntax: dictionary_name.update( {"key": value})

employee = {
    "name" : "Kuldeep",
    "department" : "Engineering",
    "role" : "GWS Admin",
    "experience" : 3,
    "status" : "Active"
}
# The employee has been promoted to senior gws admin. Update the role.
employee.update({
    "role": "Senior GWS Admin"
})
print(employee)

# Add the employee's business unit.
employee.update({
    "unit": "MSWT"
})
print(employee)

# Method2 we can use square brackets ([]) to:
# Add a new key-value pair. and Update an existing key's value.
# Syntax: dictionary_name["key"] = value

# Assign a manager to this employee
employee["manager"] = "Lisa Moreno"
print(employee)

# Add employee's work location
employee["location"] = "Pune"
print(employee)