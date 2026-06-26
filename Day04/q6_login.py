login = input("Please Enter email and password : ")
data = login.split()

if len(data) != 2:
    print("Invalid Input")
elif data[0] == "kuldeep@gmail.com" and data[1] == "admin123":
    print("Login Successful")
else:
    print("Invalid Email or Password")