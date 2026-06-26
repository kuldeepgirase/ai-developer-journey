name = input("Name: ")
eng = int(input("English: "))
math = int(input("Maths: "))
sci = int(input("Science: "))
comp = int(input("Computer: "))
total = eng + math + sci + comp
avg = total / 4
print(f"Name: {name}")
print(f"Total: {total}")
print(f"Average: {avg}")
