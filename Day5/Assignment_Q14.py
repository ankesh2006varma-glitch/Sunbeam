# Write a program to copy elements from one list to another using a loop.

list = [11,22,33,44,55]
print(f"List = {list}")

copy_list = []

for i in list:
    copy_list.append(i)
    
print(f"Copied list = {copy_list}")
