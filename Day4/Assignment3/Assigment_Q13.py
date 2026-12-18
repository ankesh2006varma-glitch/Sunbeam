# Write a function that takes a number and returns the count of digits in the number.

def count_digits(n):
    return len(str(abs(n)))

num = int(input("Enter a number : "))

count = count_digits(num)

print("Number of digits : ", count)