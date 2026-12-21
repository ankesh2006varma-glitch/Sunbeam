# Write a program to find the largest element in a list without using max()

list = [12, 25, 8, 45, 32, 18]

largest = list[0]

for num in list:
    if num > largest:
        largest = num

print(f"Largest element in the list is : {largest}")