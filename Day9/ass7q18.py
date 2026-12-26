#Q18.From a list of integers, use filter() to select even numbers, then use map() to square them.
numbers=[1,2,3,4,5,6,7,8,9]
even=lambda n:n%2==0
new_list=list(filter(even,numbers))
print(f"numbers:{numbers}")
print(f" even no:{new_list}")

sq=lambda n:n**2
square=list(map(sq,new_list))
print(f"numbers:{new_list}")
print(f"square numbers:{square}")
