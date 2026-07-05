# A frozenset is an immutable version of a set. That means once frozenset is created, you cannot modify it.
# list -> mutable vs tuple -> immutable
# set -> mutable vs frozenset -> immutable
# syntax: set_name = frozenset({value1, value2, value3, ...})

super_admin = frozenset({"Kuldeep", "Jaydeep"}) 

# This list must be never modified bcz these are permanent super admin.

print(super_admin) #frozenset({'Jaydeep', 'Kuldeep'})
print(super_admin.add("Bhushan")) #AttributeError: 'frozenset' object has no attribute 'add'

# requirement: The allowed domains must not change while th program is running.
allowed_domains = frozenset({"mcc.com", "gmail.com", "infy.com"})

