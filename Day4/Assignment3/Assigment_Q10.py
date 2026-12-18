# Write a function that takes three sides of a triangle and returns whether the triangle is valid.

def triangle(a,b,c):
    
    if(a+b)>c and (a+c)>b and (b+c)>a :
        return "Triangle is valid"
    else:
        return "Triangle is not valid"
    
a = int(input("Enter first side : "))
b = int(input("Enter second side : "))
c = int(input("Enter third side : "))

res = triangle(a,b,c) 
print(res)