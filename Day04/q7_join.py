#syntax
#separator.join(list_name) separator mhnje list mdhil values
#split chya opposite join
#split() string -> List 
#join() List -> String

skills = ["Python", "Java", "AI"]
result1 = " ".join(skills)
print(result1)

result2 = ", ".join(skills)
print(result2)

order = ["ORD", "2026", "001"]
print("-".join(order))

date = ["26", "06", "2026"]
print("/".join(date))

employee = ["EMP101", "Kuldeep", "Pune", "Infosys"]
print(", ".join(employee))

parts = ["https:", "", "chat.openai.com"]
print("/".join(parts))