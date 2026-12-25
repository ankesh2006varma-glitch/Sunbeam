# Create a class Engine with attribute power. Create a class Car that has an Engine object. Display car and engine details.

class Engine():

    def __init__(self,power:int):
        self.power = power

class Car():

    def __init__(self,engine:str,brand:str,model):
        self.engine = engine
        self.brand = brand
        self.model = model

    def car_details(self):
        print(f"Brand : {self.brand}")
        print(f"Model : {self.model}")
        print(f"Engine Power : {self.engine.power} HP")

engine1 = Engine(400)

car1 = Car(engine1,"Toyota","Fortuner")

car1.car_details()