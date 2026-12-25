# Create a class Employee with name and salary. Create a class Company that stores multiple employees.
# Add a method to display all employee details.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Company:
    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def display_employees(self):
        print("\n----- Employee Details -----\n")

        for emp in self.employees:
            print(f"Name : {emp.name}")
            print(f"Salary : {emp.salary}\n")

emp1 = Employee("Vishal", 30000)
emp2 = Employee("Rehan", 40000)
emp3 = Employee("Ankesh", 50000)

com = Company()

com.add_employee(emp1)
com.add_employee(emp2)
com.add_employee(emp3)

com.display_employees()