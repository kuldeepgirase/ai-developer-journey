# Returns a new set containing all unique elements from the both sets.
# union() combines all unique elements from two or more sets. 
# It returns a new set, the original set do not change.
# Syntax: set1.union(set2)

# Suppose we have 2 google groups.
group1 = {"Kuldeep", "Bhushan", "Sagar"}
group2 = {"Bhushan", "Shital", "Divya"}

result = group1.union(group2)
print(result)
print(group1) #Original sets remains unchanged
print(group2)

python_team = {"Python", "Git"}
backend_team = {"Git", "SQL", "Docker"}
combine_team = python_team.union(backend_team)
print(combine_team)