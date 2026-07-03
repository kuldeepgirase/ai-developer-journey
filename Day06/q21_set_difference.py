# question: Generate a list of Engineering users who are active. Exclude users who belongs
# to security team and users who have been terminated.

engineering = {
    "Kuldeep",
    "Rahul",
    "Amit",
    "Neha"
}

security = {
    "Rahul",
    "Neha"
}

terminated_users = {
    "Amit"
}

active_users = engineering.difference(security, terminated_users)
print(active_users)