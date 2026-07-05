# Checks whether two sets have NO common elements.
# Syntax: set1.isdisjoint(set2)

admin_team = {
    "Kuldeep",
    "Shital"
}

finance_team = {
    "Bhushan",
    "Jaydeep"
}

# verify whether the admin team and finance team have any common users.

print(admin_team.isdisjoint(finance_team))