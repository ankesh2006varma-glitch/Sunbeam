# From a list of numbers, use filter() to select even numbers, then use map() to square them

def even_square():

    list1 = [10,13,15,14,12,17,11,16,19,18,20]

    even = lambda n : n % 2 == 0
    even_list = list(filter(even,list1))

    square = lambda n : n **2 
    uppercase_even = list(map(square,even_list))

    print(f"List : {list1}")
    print(f"Even numbers from list : {even_list}")
    print(f"Square of even numbers from list : {uppercase_even}")

even_square()