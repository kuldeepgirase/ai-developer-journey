# Returns a new set that containing elements that are present in first set but not in second set.
# Syntax: set1.difference(set2)

# 3 Google groups

engineering = {
    "Kuldeep",
    "Bhushan",
    "Amit",
    "Divya"
}

qa = {
    "Rahul",
    "Divya"
}

devops = {
    "Kuldeep"
}

# Question: Provide a list of engineering team members who are not part of QA or Devops.

available = engineering.difference(qa, devops)
print(available) #{'Amit', 'Bhushan'}