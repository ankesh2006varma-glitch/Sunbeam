# Use map() to convert a list of strings to uppercase.

def upper():

    list_of_cities = ['pune','mumbai','delhi','karad','satara']

    upper_str = lambda str : str.upper()

    upper_cities = list(map(upper_str,list_of_cities))

    print(f"Cities : {list_of_cities}")
    print(f"Upper case cities : {upper_cities}")

upper()  