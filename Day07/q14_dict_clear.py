# The clear() method removes all key-value pair from a dictionary.
# after calling clear(), the dictionary becomes empty.
# dictionary_name.clear()

employee = {
    "name" : "Kuldeep",
    "department" : "Engineering",
    "role" : "GWS Admin",
    "experience" : 3,
    "status" : "Active"
}

# Imagine a temporary dictionary stores employee data during processing.
# After generating the report, the manager says: "Clear all temporary employee data."

employee.clear()
print(employee) #{}