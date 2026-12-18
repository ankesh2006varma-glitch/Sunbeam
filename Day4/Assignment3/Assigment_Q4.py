#  Write a function that takes the length and width of a rectangle and returns its area.

def area(length,breadth):
    area = length * breadth
    return area

length = int(input("Enter the length : "))
breadth = int(input("Enter the breadth : "))

res = area(length,breadth)
print("Area of rectangle : ",res)
