#Q19.From a list of numbers, use filter() to select numbers greater than 10, then use map() to double them
numbers=[10,20,300,40,50,60,70,80,90]
greater=lambda n:n>10
new_list=list(filter(greater,numbers))
print(f"numbers:{numbers}")
print(f" greater no:{new_list}")
double=lambda n:n*2
double=list(map(double,new_list))
print(f"numbers:{new_list}")
print(f"double numbers:{double}")

