# Write a function that takes a number and returns its factorial.

def fact(n):
    total = 1

    for i in range(1, n + 1):
        total *= i

    return total

n = int(input("Enter a number : "))
print(f"Factorial of {n} = {fact(n)}")