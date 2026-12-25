# Create a class Person with attributes : name and age. Create an object and print its details.

class Person():

    def __init__(self,Name:str,Age:int):
        self.name = Name
        self.age = Age

    def print_details(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")

p1 = Person("Ankesh",20)

p1.print_details()