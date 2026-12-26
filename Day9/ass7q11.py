#Q11.Given a list of integers, use filter() to extract all even numbers
numbers=[1,2,3,4,5,6,7,8,9]
even=lambda n:n%2==0
new_list=list(filter(even,numbers))
print(f"numbers:{numbers}")
print(f" even no:{new_list}")
