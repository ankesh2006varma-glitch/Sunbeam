#Write a function that takes a number and returns : positive negative zero

def fun(num):

    if(num>0):
        return "Number is positive"
    elif(num<0):
        return "Number is negative"
    else:
        return "Number is zero"
    
num = int(input("Enter the number : "))

res = fun(num) 
print(res)