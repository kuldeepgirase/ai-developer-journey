# Removes all element from the set.
# The set becomes empty.
# Syntax: set_name.clear()

skills = {"Java", "AI", "Python", "AWS", "SQL"}
skills.clear()
print(skills)
print(len(skills))
a = {}
b = set()
print(a) #{}
print(b) #set()
print(type(a)) #<class 'dict'>
print(type(b)) #<class 'set'>