# Write a function that takes a string and returns whether it is a palindrome.

def is_palindrome(text):
    text = text.lower()

    return text == text[::-1]

string = input("Enter a string : ")

if is_palindrome(string):
    print(string, "is a Palindrome")
else:
    print(string, "is not a Palindrome")