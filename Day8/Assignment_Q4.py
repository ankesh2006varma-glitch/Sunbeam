# Create a class Circle with radius. Add a method to calculate the area.

class Circle():

    def __init__(self,radius:float):
        self.radius = radius
        self.pi = 3.14

    def calculate_area(self):
        return self.pi * self.radius * self.radius

r1 = Circle(5)

print(f"Area of Circle : {r1.calculate_area()}")