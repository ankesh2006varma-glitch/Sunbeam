#Q2.Given a list of integers, use map() to create a new list containing the cube of each number
numbers=[1,2,3,4,5]
cube=lambda n:n**3
cube_list=list(map(cube,numbers))
print(f"numbers:{numbers}")
print(f"cube numbers:{cube_list}")
