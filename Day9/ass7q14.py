#Q14.Given a list of numbers, use filter() to extract numbers divisible by 3.
numbers=[10,20,300,40,50,60,70,80,90]
divisible_of_3=lambda n:n%3==0
new_list=list(filter(divisible_of_3,numbers))
print(f"numbers:{numbers}")
print(f" divisible_of_3 no:{new_list}")
