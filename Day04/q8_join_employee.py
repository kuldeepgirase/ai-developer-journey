employee = "EMP01,Kuldeep,Pune,Infosys"

data = employee.split(",")
print(data)
data[3] = "Google"
result = ", ".join(data)

print(result)