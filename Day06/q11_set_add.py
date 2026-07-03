# Add() adds a single element to a set only iunique value, if the element already exists, nothing happen.
# Syntax: set_name.add(element)

skills = {"Python", "AI", "AWS"}
skills.add("SQL")
print(skills)
skills.add("Python") #nothing changed bcz "Python" already exists.
print(skills)