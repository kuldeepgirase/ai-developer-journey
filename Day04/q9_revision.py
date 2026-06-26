email = "kuldeep.girase@infosys.com"

print(email.replace("@", "[at]"))

skills = "Python Java AI"
print(skills.split(" "))

data = ['Python', 'Java', 'AI']
print("|".join(data))

employee = "EMP01, Kuldeep, Pune, Infosys"
data = employee.split()
data[3] = "Google"
print(" ".join(data))

filename = "Resume.pdf"
if filename.endswith(".pdf"):
    print("Valid Resume")
else:
    print("Invalid Resume")

data = email.split("@")
print("Username : ", data[0])
print("Domain Name : ", data[1])