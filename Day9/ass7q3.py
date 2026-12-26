#Q3.Given a list of temperatures in Celsius, use map() to convert them into Fahrenheit.Formula: F = (C × 9/5) + 32
temp=[1,2,3,4,5]
fahrenheit=lambda n:(n*9/5)+32
fahrenheit_list=list(map(fahrenheit,temp))
print(f"temp:{temp}")
print(f"fahrenheit temp:{fahrenheit_list}")
