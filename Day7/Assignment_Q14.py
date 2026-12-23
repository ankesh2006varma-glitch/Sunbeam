# Given a list of strings, use filter() to keep only strings with length greater than 4.

def greater_than_4():

    list_string = ["Ram","Vikas","Om","Sagar"]

    greater = lambda n : len(n) > 4
    greater_list = list(filter(greater,list_string))

    print(f"List : {list_string}")
    print(f"Strings with length greater than : {greater_list}")

greater_than_4()