
age = int(input("Enter age : "))
name = input("Enter name : ")
city = input("Enter city name : ")

def show_details(name,age,city):
    print("Name : ",name)
    print("Age : ",age)
    print("City : ",city.upper())

show_details(name,age,city)

if(age<18):
    print("Minor")
elif(age>=18 and age<60):
    print("Adult")
elif(age>=60):
    print("Senior Citizen")
else:
    print("Invalid age")