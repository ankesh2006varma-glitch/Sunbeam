
a = int(input("Enter first number : "))
b = int(input("Enter second number : "))
c = int(input("Enter third number : "))

def maximum(a,b,c):
    if a >= b and a >= c:
        print("First number is maximum.")
    elif b >= a and b >= c:
        print("Second number is maximum.")
    else:
        print("Third number is maximum.")

maximum(a,b,c)