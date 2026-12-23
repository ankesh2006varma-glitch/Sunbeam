# Use map() to calculate the cube of each number in a list.

def cube():

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    cube = lambda n : n ** 3

    cube_list = list(map(cube,numbers))
    
    print(f"Numbers = {numbers}")
    print(f"Cube list = {cube_list}")
    
cube()