#Q5.Given a list of integers, use map() to convert all numbers into strings.
numbers=[1,2,3,4,5]
str_n=lambda n:str(n)
str_n_list=list(map(str_n,numbers))
print(f"numbers:{numbers}")
print(f"str_n numbers:{str_n_list}")