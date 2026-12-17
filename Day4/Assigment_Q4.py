
def calculate_salary():
    basic = float(input("Enter basic salary : "))

    HRA = basic * 0.20
    DA = basic * 0.10

    gross_salary = basic + HRA + DA

    if gross_salary > 50000:
        bonus = gross_salary * 0.05
    else:
        bonus = gross_salary * 0.02

    final_salary = gross_salary + bonus

    print("Basic Salary : ", basic)
    print("Gross Salary : ", gross_salary)
    print("Bonus : ", bonus)
    print("Final Salary : ", final_salary)

calculate_salary()