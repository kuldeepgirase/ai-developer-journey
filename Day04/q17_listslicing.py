skills = ["Python", "Java", "SQL", "Git", "AI"]

print(skills[:]) #Complete List
print(skills[: : 2]) #Every 2nd Element
print(skills[1: :2]) #Odd index element
print(skills[::3]) #Every 3rd element

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
print(days[::2]) #Every alternate day
print(days[5:]) #Weekend

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Aug", "Sep", "Oct", "Nov", "Dec"]
print(months[:6])
print(months[6:])

nums = [10, 20, 30, 40, 50, 60, 70, 80]

print(nums[2:7:2])
print(nums[::-2])