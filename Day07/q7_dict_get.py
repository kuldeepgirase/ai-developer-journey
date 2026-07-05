# The get() method is used to retrive the value associated with specific key.
# If the key exists: It return the value.
# If the key does not exists: It does not raise KeyError, It return none (or a default value if provided)
# Syntax: dictionary_name.get(key) or dictionary_name.get(key, default_value)

employee = {
    "name" : "Kuldeep",
    "department" : "Engineering",
    "role" : "GWS Admin",
    "experience" : 3,
    "status" : "Active"
}

# Retrive the employee's department.
department = employee["department"]
print(department)

# key doesn't exist (Phone Number)
#phone = employee["phone"]
#print(phone) #KeyError: 'phone'
phone = employee.get("phone")
print(phone)

# Using default value
eid = employee.get("id", "Employee ID Not Available")
print(eid)