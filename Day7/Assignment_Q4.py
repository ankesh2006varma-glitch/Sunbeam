# Given a list of temperatures in Celsius, use map() to convert them to Fahrenheit.
# Formula: F = (C × 9/5) + 32

def temperature():

    celcius = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    far = lambda n : (n * 9/5) + 32
    far_list = list(map(far,celcius))

    print(f"Temperature in Celcius : {celcius}")
    print(f"Temperature in Fahrenheit : {far_list}")

temperature()