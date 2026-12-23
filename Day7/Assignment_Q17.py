# Given a list of numbers, use filter() to keep only multiples of 5.

def multiple_of_5():

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    multiple_of_5 = lambda n : n % 5 == 0
    multiple_of_5_list = list(filter(multiple_of_5,numbers))

    print(f"List of numbers : {numbers}")
    print(f"Numbers which are multiples of 5 : {multiple_of_5_list}")

multiple_of_5()