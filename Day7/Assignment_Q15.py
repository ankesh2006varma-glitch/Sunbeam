# Use filter() to extract positive numbers from a list.

def pos_num():
    
    numbers = [-3,-2,-1,0,1,2,3]

    positive = lambda n : n > 0
    positive_list = list(filter(positive,numbers))

    print(f"List : {numbers}")
    print(f"Positive numbers in list : {positive_list}")

pos_num()