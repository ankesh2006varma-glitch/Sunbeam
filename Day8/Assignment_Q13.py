# Create a class Address with city and state. Create a class Person that has an Address object. Display person and address details.

class Address():

    def __init__(self, city:str,state:str):
        self.city = city
        self.state = state

    def display_address(self):
        print("City : ", self.city)
        print("State:", self.state)

class Person:

    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address


    def display_person(self):

        print("Person Details: ")
        print("Name : ", self.name)
        print("Age : ", self.age)

        print("\nAddress Details : ")
        self.address.display_address()

a1 = Address("Ichalkaranji", "Maharashtra")

p1 = Person("Ankesh", 20, a1)

p1.display_person()