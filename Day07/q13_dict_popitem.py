# The popitem() method is removes the last inserted key-value pair from the dictionary.
# and returns the removed key and value as tuple.
# pop("key")-> Removes a specific key.
# popitem()-> Removes the last inserted key automatically.
# Syntax: dictionary_name.popitem()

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
employee["last_login"] = "07-07-2026"

# The last login information is no longer required. Remove the latest field.
# Instead of writing employee.pop("last_login")
removed_item = employee.popitem()
print("Removed Item:", removed_item)
print("Updated Dictionary:", employee)