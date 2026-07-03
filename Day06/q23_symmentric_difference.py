# Returns a new set containing elements that are present in either set but not in both set.
# Syntax: set1.symmentric_difference(set2)

# Question: Generate a list of users who belong to only one department.
# Exclude users who are members of both departments.

engineering = {
    "Kuldeep",
    "Rahul",
    "Amit"
}

qa = {
    "Rahul",
    "Neha",
    "Bhushan"
}

member = engineering.symmetric_difference(qa)

print("Members of both departments are: ", member)