# Stores unique elemets
# Duplicate values are automatically removed.
# Syntax: {value1, value2, value3, ...}


skills = {"Python", "AI", "SQL", "AI", "AWS", "AI"}
print(skills) #{'AI', 'Python', 'AWS', 'SQL'}  

numbers = {12, 20, 30, 40, 50, 60, 20, 12, 20}
print(numbers)
print(len(numbers)) #6

# A set stores elements using a Hash Table, not indexes. Therefore, elements are stored in insertion oder,
# So the printed order can change.