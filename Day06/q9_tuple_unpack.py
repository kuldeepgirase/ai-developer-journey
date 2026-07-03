# Assigns tuple elemnts to multiple variables.
# syntax: var1, var2, var3 = tuple_name

employee = ("Kuldeep", 101, "Infosys")
name, emp_id, company_name = employee #this is unpacking

print(name)
print(emp_id)
print(company_name)

#if the number of element variales and tuple elements are different then output is ValueError:not value to unpack
