#Q6.Given a list of strings, use map() to convert all strings to uppercase.
numbers=["vishal","shreyash","raiyan","manthan"]
uppercase=lambda n:n.upper()
uppercase_list=list(map(uppercase,numbers))
print(f"numbers:{numbers}")
print(f"uppercase :{uppercase_list}")