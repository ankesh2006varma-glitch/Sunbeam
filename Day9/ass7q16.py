#Q16.Given a list of strings, use filter() to keep only strings with length greater than 4
names=["vishal","shr","raiyan","manthan"]
length=lambda n:len(n)>4
length_list=list(filter(length,names))
print(f"names:{names}")
print(f"length :{length_list}")