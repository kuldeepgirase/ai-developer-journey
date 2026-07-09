employees = [
    {
        "id": 101,
        "name": "Kuldeep",
        "department": "Engineering",
        "experience": 3,
        "salary": 60000,
        "status": "Active"
    },
    {
        "id": 102,
        "name": "Shital",
        "department": "HR",
        "experience": 2,
        "salary": 45000,
        "status": "Active"
    },
    {
        "id": 103,
        "name": "Bhushan",
        "department": "Engineering",
        "experience": 5,
        "salary": 75000,
        "status": "Inactive"
    }
]

def calculate_bonus(employee):
    if employee["status"] != "Active":
        employee["bonus"] = 0
        employee["total_salary"] = employee["salary"]
        return employee
    if employee["department"] == "Engineering" and employee["experience"] >= 3:
        bonus = int(employee["salary"] * 0.20)
    elif employee["department"] == "HR" and employee["experience"] >= 3:
        bonus = int(employee["salary"] * 0.10)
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

def find_highest_bonus(employees):
    highest_employee = employees[0]
    for employee in employees:
        if employee["bonus"] > highest_employee["bonus"]:
            highest_employee = employee
    return highest_employee

# This function processes one employee completely.
def process_employee(employee):
    # Calculate Bonus
    updated_employee = calculate_bonus(employee)
    
    # Generate Report
    generate_report(updated_employee)

    # Return updated employee
    return updated_employee

# Process every employee
for employee in employees:
    process_employee(employee)
winner = find_highest_bonus(employee)
print("\n==========================")
print("   Highest Bonus Employee   ")
print("\n==========================")

print(f"Name        : {winner['name']}")
print(f"Bonus       : {winner['bonus']}")
print("===========================")