# Use filter() to create a list of even numbers from a given list.

def even_num():
    
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    even = lambda n : n % 2 == 0
    even_list = list(filter(even,numbers))

    print(f"List : {numbers}")
    print(f"Even numbers in list : {even_list}")

even_num()