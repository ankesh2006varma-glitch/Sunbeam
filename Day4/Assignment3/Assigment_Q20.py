# Write a function that takes two numbers and an op (+ , * / ) and returns the calculated result.

def calculator(num1, num2, op):

    if op == '+':
        return num1 + num2

    elif op == '-':
        return num1 - num2

    elif op == '*':
        return num1 * num2

    elif op == '/':
        if num2 == 0:
            return "Cannot divide by zero"
        return num1 / num2

    else:
        return "Invalid operator"

num1 = float(input("Enter first number : "))
num2 = float(input("Enter second number : "))

op = input("Enter op (+ - * /) : ")

result = calculator(num1, num2, op)

print("Result = ",result)