# Write a program to find the smallest element in a list without using min()

list = [12, 25, 8, 45, 32, 18]

smallest = list[0]

for num in list:
    if num < smallest:
        smallest = num

print(f"Smallest element in the list is : {smallest}")