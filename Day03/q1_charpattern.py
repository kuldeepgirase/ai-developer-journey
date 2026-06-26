ch = 69 
for i in range(5):
    ch = 69 - i
    for j in range(i + 1):
        print(chr(ch), end="")
        ch = ch + 1
    print()