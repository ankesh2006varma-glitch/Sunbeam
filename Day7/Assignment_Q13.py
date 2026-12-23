# Use filter() to extract numbers greater than 50 from a list.

def greater_than_50():

    numbers = [11, 22, 33, 44, 55, 66, 77, 88, 99]

    greater = lambda n : n > 50
    greater_list = list(filter(greater,numbers))

    print(f"List : {numbers}")
    print(f"Even numbers in list : {greater_list}")

greater_than_50()