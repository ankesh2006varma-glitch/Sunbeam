#Write a python program to find an area of rectangle and perimeter of rectangle.

length = int(input("Enter the length of rectangle : "))
breadth = int(input("Enter the breadth of rectangle : "))
area = length * breadth
perimeter = 2*(length + breadth)
print("Area of rectangle : ",area)
print("Perimeter of rectangle : ",perimeter)