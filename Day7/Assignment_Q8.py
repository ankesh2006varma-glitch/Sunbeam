# Use map() to add 5 to every element in a list.

def add():

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    add_list = lambda n : n + 5
    add_list = list(map(add_list,numbers))

    print(f"Numbers = {numbers}")
    print(f"List after adding 5 = {add_list}")

add()

