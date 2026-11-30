# Task 8: Employee Salary Manager
# Topics: Lists, Dictionaries & Functions
# Store employees as dictionaries inside a list. Each record has an ID, name, and basic salary. Write functions to add an employee, search by ID, and calculate salary after a fixed allowance. Use a menu loop.

employees=[]
allowance=5000

def add_employee():
    emp_id=int(input("Enter Employee ID: "))
    for employee in employees:
        if employee["id"]==emp_id:
            print(f"Employee Id is Already Exists")
            return

    name=input("Enter Employee Name: ")
    salary=float(input("Enter Employee Basic Salary: "))

    employee={
        "id":emp_id,
        "name":name,
        "salary":salary
    }
    employees.append(employee)

    print("Employee Added Successfully ")


def search_employee():
    emp_id=int(input('Enter Employee ID to search: '))
    for employee in employees:
        if employee["id"] == emp_id:
            print("\n Employee Found")
            print("ID: ",employee["id"])
            print("Name: ",employee["name"])
            print("Salary: ",employee["salary"])
        else:
            print("Employee Not Found, 404")

def calculate_salary():
    emp_id=int(input("Enter Employee ID: "))

    for employee in employees:
        if employee["id"]==emp_id:
            final_salary = employee["salary"]+allowance

            print("\n Salary Details")
            print("Employee: ",employee["name"])
            print("Basic Salary: ",employee["salary"])
            print("Fixed Allowance :",allowance)
            print("Final Salary :",final_salary)
            return
        else:
            print("Employee Not Found , 404")

while True:
    print("\n ============== Employee Salary Manager================")
    print("1. Add Employee")
    print("2. Search Existing Employee")
    print("3. Calculate Salary")
    print("4. Exit")

    choice=int(input("Enter the following (1,2,3,4): "))

    if choice == 1:
        add_employee()
    elif choice== 2:
        search_employee()
    elif choice== 3:
        calculate_salary()
    elif choice== 4:
        print("Thank you for using Employee Salary Management System")
        break
        # loop=False
    else:
        print("Inavalid Choice! Please Enter (1, 2, 3, 4)")


    