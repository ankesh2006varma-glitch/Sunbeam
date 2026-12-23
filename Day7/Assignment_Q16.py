# Use filter() to remove empty strings from a list.

def remove_empty():

    list_string = ["Ram","","Vikas","","Sagar"]

    greater = lambda n : len(n) > 0 
    updated_list = list(filter(greater,list_string))

    print(f"List : {list_string}")
    print(f"List after removing empty strings : {updated_list}")

remove_empty()