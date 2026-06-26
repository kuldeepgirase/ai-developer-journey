#strip() string chya starting and ending madhle unwanted spaces remove krto
#strip() Left + Right spaces remove
#lstrip() Left spaces remove
#rstrip() Right spaces remove

text = "   Python   "
print(text.strip())
print(text.lstrip())
print(text.rstrip())

password = "  admin123  "

if password.strip() == "Admin123" :
    print("Login Success")
else:
    print("Wrong Password")

lang = "   Python Programming  "
print(len(lang)) #count include spaces
print(len(lang.strip())) #remove left right spaces