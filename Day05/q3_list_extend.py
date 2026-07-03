# Adds all elements from another list.

# Syntax:
# list_name.extend(another_list)

backend_skills = ["Python", "FastAPI"]
devops_skills = ["Git", "Docker", "Linux"]

backend_skills.extend(devops_skills)

print(backend_skills)