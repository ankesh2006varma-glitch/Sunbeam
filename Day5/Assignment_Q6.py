#  Write a program to count how many even numbers are present in a list.

list = [15,22,55,32,19,28,42,24,12,47,55]
count = 0

for i in range(0,len(list)):

    if(list[i] %2 == 0):
        count += 1

print(f"Even numbers in list : {count}")