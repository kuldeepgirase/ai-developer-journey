# The pop() method is used to: Remove a specific key-value pair / Return the value of the removed key.
# Syntax: dictionary_name.pop("key")

employee = {
    "name" : "Kuldeep",
    "department" : "Engineering",
    "role" : "GWS Admin",
    "experience" : 3,
    "license": "Enterprise Plus",
    "status" : "Active",
    "location": "Pune",
    "manager": "Lisa Moreno"
}

# Employee left the company, so the manager information should br removed from the record.
employee.pop("manager")
print(employee)

# Remove the employee's work location.
employee.pop("location")
print(employee)

# Returning the removed value.
removed = employee.pop("license")
print(removed) #Enterprise Plus