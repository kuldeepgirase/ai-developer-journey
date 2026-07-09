employees = []
number_of_employees = int(input("Enter number of employees: "))

for i in range (number_of_employees):
    print(f"\nEnter Employee {i + 1} Details")
    name = input("Enter Name:  ")
    department = input("Enter Department: ")
    salary = int(input("Enter Salary: "))
    experience = int(input("Enter Experience: "))
    status = input("Enter Status: ")
    employee = {
        "name": name,
        "department": department,
        "salary": salary,
        "experience": experience,
        "status": status
    }
    employees.append(employee)
print("\nAll Employees")
print(employees)

def calculate_bonus(employee):
    if employee["status"] != "Active":
        employee["bonus"] = 0
        employee["total_salary"] = employee["salary"]
        return employee
    if employee["experience"] >= 3 and  employee["department"] == "MSWT":
        bonus = int(employee["salary"] * 0.20)
    elif employee["experience"] >= 3 and employee["department"] == "Testing":
        bonus = int(employee["salary"] * 0.10)
    elif employee["experience"] >= 4 and employee["department"] == "HR":
        bonus = int(employee["salary"] * 0.05)
    else:
        bonus = 0
    employee["bonus"] = bonus
    employee["total_salary"] = employee["salary"] + bonus
    return employee

def generate_report(employee):
    print("\n==========================")
    print(f"Name        : {employee['name']}")
    print(f"Department  : {employee['department']}")
    print(f"Salary      : {employee['salary']}")
    print(f"Bonus       : {employee['bonus']}")
    print(f"Status      : {employee['status']}")
    print(f"Total Salary: {employee['total_salary']}")
    print("===========================")

def highest_bonus(employees):
    highest_bonus = employees[0]
    for employee in employees:
         if employee["bonus"] > highest_bonus["bonus"]:
            highest_bonus = employee
    return highest_bonus

def winner_of_bonus(winner):
    print("\n==========================")
    print("\n==========================")
    print("   Highest Bonus Employee   ")
    print("==========================")

    print(f"Name        : {winner['name']}")
    print(f"Bonus       : {winner['bonus']}")
    print("===========================")

def process_employee(employee):
    updated_emp = calculate_bonus(employee)
    generate_report(updated_emp)
    
   
    return updated_emp
# Process every employee (Main)
for employee in employees:
    process_employee(employee)
winner = highest_bonus(employees)
winner_of_bonus(winner)