#  Write a function that takes a number as input and returns whether number is even or odd.

def even_odd(num):

    if(num%2 == 0):
        return "Number is Even"
    else:
        return "Number is Odd"

num = int(input("Enter the number : "))
res = even_odd(num)
print(res)