# Write a program to remove duplicate elements from a list.

list = [1, 2, 3, 2, 5, 2]
new_list = []

print(f"Orignal list : {list}")

for n in list:
    if n not in new_list:
        new_list.append(n)

print(f"List after removing : {new_list}")
