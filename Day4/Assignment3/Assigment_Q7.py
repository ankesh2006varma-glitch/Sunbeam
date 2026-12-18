# Write a function that takes a year as input and returns whether it is a leap year.

def leap(year):
    
    if(year%4==0 and year%100!= 0) or (year%400==0):
        return "Leap Year"
    else:
        return "Not a Leap Year"

year = int(input("Enter the year : "))
res = leap(year)
print(res)