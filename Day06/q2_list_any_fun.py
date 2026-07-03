# Returns True if at least one element is True.
# Syntax: any(iterable)
# 0 -> False
# Non-zero numbers(10, -5, 100)-> True
# Emply string name = "" -> False
# Anything inside string = True


data = [False, False, True, False]
print(any(data))
