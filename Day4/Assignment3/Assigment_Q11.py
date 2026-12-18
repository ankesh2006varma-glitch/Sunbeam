# Write a function that takes a number n and returns the sum of numbers from 1 to n.

def sum_numbers(n):
    total = 0

    for i in range(1, n + 1):
        total += i

    return total

n = int(input("Enter a number : "))
print(f"Sum of numbers = {sum_numbers(n)}")