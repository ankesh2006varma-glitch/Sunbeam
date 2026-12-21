# Write a program to find common elements between two lists.

list1 = [15,22,30,25,5,12]
list2 = [12,9,22,17,30,24]

c_list = []

for i in list1:
    if i in list2:
        c_list.append(i)
print(f"Common elements : {c_list}")