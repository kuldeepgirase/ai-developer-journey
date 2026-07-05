# The keys() method returns all the keys from a dictionary.
# Sometimes we don't need values- we only want to know what information is available.
# Syntax: dictionary_name.keys()


# Imagine you receive emp information from the gws API.
employee = {
    "name" : "Kuldeep",
    "department" : "Engineering",
    "role" : "GWS Admin",
    "experience" : 3,
    "status" : "Active"
}

# What information is available for this user?
print(employee.keys())