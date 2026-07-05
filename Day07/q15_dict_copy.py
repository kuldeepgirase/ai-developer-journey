# The copy() method creates a new and independent copy of a dictionary.
# Changes made to the copied dictionary do not affect the original dictionary.
# Syntax: dictionary_name.copy()

employee = {
    "name" : "Kuldeep",
    "department" : "Engineering",
    "role" : "GWS Admin",
    "experience" : 3,
    "status" : "Active"
}

# Suppose you're updating employee information. Before making changes, your manager says:
# Keep a backup of the original employee record.

backup_employee = employee.copy()

# Change the status of employee "Inactive"
backup_employee["status"] = "Inactive"

print("Original:", employee)
print("Backup:", backup_employee)