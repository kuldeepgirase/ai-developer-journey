#format() is an older formatting method.
#f-string is newer (Python 3.6+), more readable, easier to write, and generally faster.
name = "Kuldeep"
company = "Infosys"
city = "Pune"
role = "Python Developer"
eid = "EMP101"
department = "Google Workspace"
email = "kuldeep@gmail.com"

print(f"Hello {name}, Welcome to {company}")
print(f"{name} Lives {city}")
print(f"{name} is a {role}")
print(f"Employee {eid} works in {department} at {city}")
print(f"Domain = {email.split('@')[1]}")

