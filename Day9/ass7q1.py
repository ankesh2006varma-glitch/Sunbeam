#Q1.Given a numbers of integers, use map() to create a new numbers containing the square of each number
numbers=[1,2,3,4,5]
sq=lambda n:n**2
square=list(map(sq,numbers))
print(f"numbers:{numbers}")
print(f"square numbers:{square}")
