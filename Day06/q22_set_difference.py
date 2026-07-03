# Generate a list of Engineering users who are not part of the QA team and are not interns.

engineering = {"Kuldeep", "Rahul", "Amit", "Neha"}

qa = {"Rahul", "Bhushan"}

interns = {"Amit"}

engineering_users = engineering.difference(qa, interns)
print("Active Engineering Users: ", engineering_users)