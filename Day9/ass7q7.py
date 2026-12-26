#Q7.Given a list of names, use map() to return the length of each name.
names=["vishal","shreyash","raiyan","manthan"]
length=lambda n:len(n)
length_list=list(map(length,names))
print(f"names:{names}")
print(f"length :{length_list}")