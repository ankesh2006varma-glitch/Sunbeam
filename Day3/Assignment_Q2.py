#Write a python program to convert celcius to fahrenheit vice versa.

celcius = float(input("Enter the temperature in celcius : "))
fahrenheit = (celcius * 1.8) + 32
print("Temperature in Fahrenheit = ",fahrenheit)

celcius = (fahrenheit-32) / 1.8
print("Temperature in Celcius = ",celcius)
