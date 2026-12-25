# Create a class Temperature with a Celsius value. Add a method to convert it to Fahrenheit.

class Temperature():

    def __init__(self,celcius:float):
        self.celcius = celcius

    def c_to_f(self):
        return (self.celcius * 9/5) + 32

t1 = Temperature(37)

print(f"Temperature in celcius : {t1.celcius}")
print(f"Temperature in fahrenheit : { t1.c_to_f()}")