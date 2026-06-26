#syntax
#text.split() eka string la multiple parts madhe divide krto
#Return Type is List 

text = " Python Java AI"
print(text.split())

email = "kuldeep@gmail.com"
print(email.split("@")) #OUTPUT ['kuldeep', 'gmail.com']

resume = "Kul.pdf"
print(resume.split("."))

order = "ORD-2026-001"
print(order.split("-"))

record = "EMP101 Kuldeep Pune Infosys"
data = record.split()
print("EMP Id : ", data[0])
print("EMP Name : ", data[1])
print("City : ", data[2])
print("Company : ", data[3])
