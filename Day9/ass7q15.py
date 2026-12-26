#Q15.Given a list of numbers, use filter() to extract negative numbers
numbers=[10,20,-300,40,-50,60,-70,80,-90]
negative_no=lambda n:n<0
new_list=list(filter(negative_no,numbers))
print(f"numbers:{numbers}")
print(f" negative_no no:{new_list}")
