# Create a class Battery with capaCapacity. Create a class Mobile that contains a Battery object. Display mobile and battery details.

class Battery():

    def __init__(self,capacity:int):
        self.capacity = capacity

    def display_battery(self):
        print(f"Battery Capacity : {self.capacity}mAh")

class Mobile:

    def __init__(self, brand:str,model:str,battery):
        self.brand = brand
        self.model = model
        self.battery = battery

    def display_mobile(self):

        print("Mobile Details : ")
        print("Brand : ",self.brand)
        print("Model : ",self.model)


        print("\nBattery Details : ")
        self.battery.display_battery()

b1 = Battery(5000)

m1 = Mobile("Samsung","S23 Ultra",b1)

m1.display_mobile()