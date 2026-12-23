# From a list of strings, use filter() to select strings longer than 3 characters
# then use map() to convert them to uppercase

def greater_than_3():

    list_string = ["Ram","Vikas","Om","Sagar"]

    greater = lambda n : len(n) > 4
    greater_list = list(filter(greater,list_string))

    upper_str = lambda str : str.upper()
    uppercase_greater = list(map(upper_str,greater_list))

    print(f"List : {list_string}")
    print(f"Strings with length greater than : {greater_list}")
    print(f"Length of strings greater than 3 : {uppercase_greater}")

greater_than_3()