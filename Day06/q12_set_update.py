# Adds multiple elements to the set. 
# Syntax: set_name.update(iterable)

backend = {"Python", "Java", ".Net"}
database = {"SQL", "MangoDB"}
tools = {"Git", "VS Code"}
tools.add("Docker")
backend.update(database)
backend.update(tools)


print(backend)
print(tools)
