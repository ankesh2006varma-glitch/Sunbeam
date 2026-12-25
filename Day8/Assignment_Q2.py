# Create a class Car with attributes : brand and model. Add a method to display car details.

class Car():

    def __init__(self,Brand:str,Model:str):
        self.brand = Brand
        self.model = Model

    def print_details(self):
        print(f"Brand : {self.brand}")
        print(f"Model : {self.model}")

c1 = Car("Mahindra","Scorpio")

c1.print_details()