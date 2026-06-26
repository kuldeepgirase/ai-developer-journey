balance=int(input("Balance: "))
kyc=input("KYC yes/no: ")
if balance>=1000:
    if kyc.lower()=="yes":
        print("Withdrawal Allowed")
    else:
        print("Complete KYC First")
else:
    print("Insufficient Balance")
