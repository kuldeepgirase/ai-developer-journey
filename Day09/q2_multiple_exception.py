try:    
    employee_id = int(input("Enter Employee ID: ")) 
    print(employee_id)
except ValueError:
    print("Invalid Input. Please enter numbers only.")
except KeyboardInterrupt:
    print("Please don't press Ctrl + C.")