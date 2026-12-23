# Use map()to multiply each element of a list by 10.

def multiply():

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    mul = lambda n : n* 10
    mul_list = list(map(mul,numbers))

    print(f"Numbers = {numbers}")
    print(f"Multiplication list = {mul_list}")

multiply()