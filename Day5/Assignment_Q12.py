# Write a program to create a new list containing only numbers greater than 10.

list = [5,12,9,20,2,34,7]
new_list = []

for i in range(0,len(list)):

    if(list[i] > 10):
        new_list.append(list[i])

print(f"New list : {new_list}")