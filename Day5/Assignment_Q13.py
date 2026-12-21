# Write a program to reverse a list without using slicing or reverse().

list = [11,22,33,44,55]
print(f"List = {list}")

rev_list = []

for i in list:
    rev_list.insert(0,i)

print(f"Reverse list = {rev_list}")
