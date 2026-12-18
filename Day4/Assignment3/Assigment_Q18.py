# Write a function that takes a string and returns the count of vowels in the string

def count_vowels(text):
    count = 0

    for char in text:
        if char.lower() in "aeiou":
            count += 1

    return count

string = input("Enter a string : ")

print(f"Number of vowels : {count_vowels(string)}")