#Q13.Given a list of numbers, use filter() to extract numbers greater than 50
numbers=[10,20,300,40,50,60,70,80,90]
greater=lambda n:n>50
new_list=list(filter(greater,numbers))
print(f"numbers:{numbers}")
print(f" greater no:{new_list}")
