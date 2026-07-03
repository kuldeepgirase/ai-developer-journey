# Removes and returns a random element from the set.
# Syntax: set_name.pop()

skills = {"Python", "SQL", "AI", "Java"}
removed = skills.pop()
print("Removed:", removed)
print("Remaining: ", skills)
#skills.pop(1) -> TypeError: set.pop() takes no arguments