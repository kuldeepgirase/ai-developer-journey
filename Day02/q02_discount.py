amount = int(input("Amount: "))
if amount >= 5000:
    print("20% Discount")
elif amount >= 3000:
    print("10% Discount")
elif amount >= 1000:
    print("5% Discount")
else:
    print("No Discount")

