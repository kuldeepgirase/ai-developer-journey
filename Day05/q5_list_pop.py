# Removes and returns an element by index.
# If no index is provided, it removes the last element.

# Syntax:
# list_name.pop(index)

files = ["Resume.pdf", "Photo.jpg", "Notes.txt"]

files.pop() # Delete the last updloaded file

print(files)

skills = ["Python", "Java", "SQL"]

removed = skills.pop(1)

print(removed)
print(skills)