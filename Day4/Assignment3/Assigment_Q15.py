# Write a function that takes a number and returns whether it is a palindrome.

def is_palindrome(num):
    original = str(num)

    reversed_num = original[::-1]

    return original == reversed_num

number = int(input("Enter a number : "))

if is_palindrome(number):
    print(number, "is a Palindrome")
else:
    print(number, "is not a Palindrome")