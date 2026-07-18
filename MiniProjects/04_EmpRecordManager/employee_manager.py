# -------------------------------------
# Project Name : Employee Record Manager
# Author       : Kuldeep Girase
# Description  : A CRUD application to manage employee records using file handling.
# --------------------------------------


# Keeps showing the menu until the user chooses Exit.
while True:

    # Displays the Application Title.
    print("\n===== Employee Record Manager =====")

    # Displays the menu options.
    print("1. Add new employee")
    print("2. View Existing Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    # Takes the user's menu choice.
    choice = input("Enter your choice: ")

    # Choice 1 Add Employee
    if choice == "1":
        
        # Takes Employee ID from the user.
        emp_id = int(input("Enter Employee ID: "))

        # Takes Employee Name from the user.
        name = input("Enter Name: ")
        
        # Takes Employee Department from the user.
        department = input("Enter Department: ")

        # Opens the file in append mode so new records are added without removing existing data.
        with open("employees.txt", "a") as file:

            # Writes Employee ID into the file.
            file.write(f"EMP_ID: {emp_id}\n")
            
            # Writes Employee Name into the file.
            file.write(f"Name: {name}\n")

            # Writes Employee Department into the file.
            file.write(f"Department: {department}\n")
            print("-----------------------------\n")
        
        # Displaying a success message after saving the employee.
        print("Employee Added Successfully.")
    
    # Choice 2 View Employee
    elif choice == "2":

        # Opens the file in read mode.
        with open("employees.txt", "r") as file:

            # Reads the entire file as a single string.
            data = file.read()
            
            # Displaying a heading before printing employee records.
            print("\n===== Employees Record =====")
            
            # Print all employee records.
            print(data)
       
        print("--------------------------------")
    
    # Choice 3 Search Employee
    elif choice == "3":

        # Takes Employee ID need to be searched.
        search_id = input("Enter Employee ID to Search: ")

        # Keeps track of whether the employee is found.
        found = False
        
        # Opens the file in read mode.
        with open("employees.txt", "r") as file:

            # Read all lines into a list.
            lines = file.readlines()

            # Moves through the list 3 lines at a time because each employee record contain 3 lines.
            for i in range(0, len(lines), 3):

                # Checks whether the current Employee ID matches the entered Employee ID.
                if lines[i].strip() == f"EMP_ID: {search_id}":

                    # Displays the matching Employee details.
                    print("====== Employee Found ======")
                    print(lines[i].strip())
                    print(lines[i + 1].strip())
                    print(lines[i + 2].strip())

                    # Marks the employee as found.
                    found = True

                    # Stop searching because the employee has already been found.
                    break

            # Displays this message if no matching employee id exists.
            if not found:
                print("Employee Not Found.")


    # Choice 4 Update Employee
    elif choice == "4":

        # Takes Employee ID whose details need to be updated.
        search_id = input("Enter Employee ID to Search: ")

        # Keeps track of whether the employee is exists.
        found = False

        # Opens the file in read mode.
        with open("employees.txt", "r") as file:

            # Read all lines into a list.
            lines = file.readlines()

            # Moves through each employee records.
            for i in range(0, len(lines), 3):

                # Checks whether the current Employee ID matches the entered Employee ID.
                if lines[i].strip() == f"EMP_ID: {search_id}":

                    # Takes the updated employee name.
                    updated_name = input("Enter Name for Update: ")

                    # Takes the updated employee department.
                    updated_department = input("Enter Department for Update: ")

                    # Replaces the old employee name with the new one.
                    lines[i + 1] = f"Name: {updated_name}\n"

                    # Replaces the old employee department with the new one.
                    lines[i + 2] = f"Department: {updated_department}\n"

                    # Opens the file in write mode to save updated records.
                    with open("employees.txt", "w") as file:

                        # Writes all updated records back into the file.
                        file.writelines(lines)

                    # Marks the employee as updated
                    found = True
                    print("Employee Updated Successfully.")

                    # Stop checking further records.
                    break

            # Displays this message if no matching employee id exists.
            if not found:
                print("Employee Not Found.")
    
    # Choice % Delete Employee
    elif choice == "5":
        search_id = input("Enter Employee ID to Search: ")

        # Keeps track of whether the employee is found.
        found = False

        # Opens the file in read mode.
        with open("employees.txt", "r") as file:

            # Read all lines into a list.
            lines = file.readlines()

            # Moves through each employee records 3 lines at a time.
            for i in range(0, len(lines), 3):

                # Checks whether the current Employee ID matches the entered Employee ID.
                if lines[i].strip() == f"EMP_ID: {search_id}":

                    # Removes the Employee Records
                    del lines[i: i+3]

                    # Opens the file in write mode.
                    with open("employees.txt", "w") as file:

                        # Saves the remaining employee records.
                        file.writelines(lines)

                    # Marks the employee as deleted.
                    found = True
                    print("Employee Deleted Successfully.")

                    # Stop searching because the employee has already been found.
                    break

            # Displays this message if no matching employee id exists.
            if not found:
                print("Employee Not Found.")

    elif choice == "6":

        # Displays a message before closing the application.
        print("Program Closed")

        # Exit the while lopp and stops the program.
        break
    
    
    else:
        print("Invalid Input")
    
