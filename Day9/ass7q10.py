#Q10.Given a list of numbers, use map() to return a list where each number is multiplied by 5
numbers=[1,2,3,4,5]
new_list=[]
sq=lambda n:n*5
new_list=list(map(sq,numbers))
print(f"numbers:{numbers}")
print(f" each number is multiplied by 5:{new_list}")
