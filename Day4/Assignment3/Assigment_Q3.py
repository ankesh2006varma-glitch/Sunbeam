# Write a function that takes a number and returns its square and cube.

def square_and_cube(num):

    square = num ** 2
    cube = num ** 3

    return square, cube

num = int(input("Enter the number : "))

s,c = square_and_cube(num)

print("Square = ",s)
print("Cube = ",c)