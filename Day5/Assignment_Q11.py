# Write a program to create a new list containing only even numbers from an existing list.

list = [15,22,55,32,19,28,42,24,12,47,55]
even_list = []

for i in range(0,len(list)):

    if(list[i] %2 == 0):
        even_list.append(list[i])

print(f"New list : {even_list}")