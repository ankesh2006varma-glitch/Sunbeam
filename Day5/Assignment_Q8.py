# Write a program to count positive and negative numbers in a list.

list = [-3,-2,-1,0,1,2,3]
count_pos = 0
count_neg = 0

for i in range(0,len(list)):

    if(list[i] > 0):
        count_pos += 1
    elif(list[i] < 0):
        count_neg += 1

print(f"Positive numbers in list : {count_pos}")
print(f"Negative numbers in list : {count_neg}")