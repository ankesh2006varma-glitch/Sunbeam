# Create a class Calculator with methods : add(a, b) subtract(a, b) multiply(a, b) divide(a, b)

class Calculator():

    def __init__(self,a:int,b:int):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
            return self.a - self.b

    def multiply(self):
            return self.a * self.b

    def divide(self):
            return self.a / self.b

c1 = Calculator(12,4)

print(f"Addition : {c1.add()}")
print(f"Subtraction : {c1.subtract()}")
print(f"Multiplication : {c1.multiply()}")
print(f"Division : {c1.divide()}")
