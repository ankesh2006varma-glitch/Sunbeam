# Given a list of numbers, use filter() to select numbers greater than 10
# then use map() to double them

def greater_double():

    list1 = [12,3,18,5,20,7,10]

    greater = lambda n : n > 10
    greater_list = list(filter(greater,list1))

    double = lambda n : n + n 
    double_of_greater = list(map(double,greater_list))

    print(f"Numbers in list : {list1}")
    print(f"Greater than 10 numbers from list : {greater_list}")
    print(f"Double of greater than 10 numbers from list : {double_of_greater}")

greater_double()