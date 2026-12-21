# Write a program to remove all occurrences of a given element from a list.

list = [1, 2, 3, 2, 5, 2]
n = int(input("Enter element to remove : "))

while n in list:
    list.remove(n)

print(list)