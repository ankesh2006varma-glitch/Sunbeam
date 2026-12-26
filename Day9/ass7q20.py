#Q20.From a list of strings, use filter() to select strings longer than 3 characters, then use map() to convert themto lowercase.
names=["vishal","shr","raiyan","manthan"]
new=lambda n:len(n)>3
new_list=list(filter(new,names))
print(f"names:{names}")
print(f"new :{new_list}")

uppercase=lambda n:n.upper()
uppercase_list=list(map(uppercase,new_list))
print(f"numbers:{new_list}")
print(f"uppercase :{uppercase_list}")