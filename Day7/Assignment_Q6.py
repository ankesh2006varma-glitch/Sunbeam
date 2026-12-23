# Given two lists of numbers, use map() to create a new list containing the sum of corresponding elements.

def sum():
    
    list1 = [1,2,3,4,5]
    list2 = [6,7,8,9,10]

    result = list(map(lambda x,y : x+y, list1, list2))
    print(f"The sum of two lists : {result}")
    
sum()