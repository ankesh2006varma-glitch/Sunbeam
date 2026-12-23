# Use map() to find the length of each string in a list of names.

def length():
    
    names = ["Ankesh","Manthan","Shreyash","Vishal","Rehan"]

    length_list = list(map(len,names))
    
    print(f"List of names : {names}")
    print(f"String length list : {length_list}")

length()