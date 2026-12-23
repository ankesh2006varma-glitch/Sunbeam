# Use map() to convert a list of integers into a list of strings.

def convert():

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    str_list = list(map(str,numbers))
    
    print(f"Numbers : {numbers}")
    print(f"String list : {str_list}")
    
convert()