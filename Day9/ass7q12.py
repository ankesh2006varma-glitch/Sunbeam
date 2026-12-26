#Q12.Given a list of integers, use filter() to extract all odd numbers.
numbers=[1,2,3,4,5,6,7,8,9]
odd=lambda n:n%2!=0
new_list=list(filter(odd,numbers))
print(f"numbers:{numbers}")
print(f" odd no:{new_list}")
