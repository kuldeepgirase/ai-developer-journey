num=int(input("Number: "))
c=0
i=1
while i<=num:
    if num%i==0:
        c+=1
    i+=1
print("Prime Number" if c==2 else "Not Prime Number")
